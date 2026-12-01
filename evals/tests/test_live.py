"""Unit tests for the live yardstick (live.py, live_table.py). No model calls.
Run: python3 -m unittest discover -s evals/tests
"""
import csv, gzip, io, json, os, shutil, sys, tarfile, tempfile, unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import live, live_table  # noqa: E402

MARK = {"home": "/Users/jane", "user": "jane", "host": "janes-mac"}


def write_run(out, rid, cost=1.0, result=True, extra=None, seconds=10):
    d = os.path.join(out, "runs", rid)
    os.makedirs(d, exist_ok=True)
    lines = [json.dumps({"type": "system", "subtype": "init", "claude_code_version": "9.9.9", "model": "m",
                         "plugins": ["secret-plugin"], "memory_paths": ["/Users/jane/.claude/x"]})]
    if result:
        ev = {"type": "result", "subtype": "success", "total_cost_usd": cost, "is_error": False,
              "modelUsage": {"claude-test-1": {}}, "result": "done", "credential_expires_at": "2027-01-01"}
        ev.update(extra or {})
        lines.append(json.dumps(ev))
    open(os.path.join(d, "transcript.jsonl"), "w").write("\n".join(lines) + "\n")
    json.dump({"seconds": seconds}, open(os.path.join(d, "meta.json"), "w"))


class FakeRunner:
    """Stands in for run.py: writes a run folder with a transcript. fail_first: failures before success."""
    def __init__(self, cost=1.0, fail_first=0, always_fail=False):
        self.cost, self.fail_first, self.always_fail, self.calls, self.n = cost, fail_first, always_fail, [], 0

    def __call__(self, task, arm, model, out):
        self.calls.append((task, arm))
        self.n += 1
        rid = "r%03d" % self.n
        fail = self.always_fail or len(self.calls) <= self.fail_first
        write_run(out, rid, self.cost, result=not fail)
        return {"run_id": rid, "status": 0}


class Tmp(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.out = os.path.join(self.tmp, "out")
        os.makedirs(os.path.join(self.out, "runs"))


class CellOrder(unittest.TestCase):
    def test_complete_and_unique(self):
        c = live.cell_order(3)
        self.assertEqual(len(c), len(live.TASKS) * len(live.ARMS) * 3)
        self.assertEqual(len(set(c)), len(c))

    def test_seeded_and_stable(self):
        self.assertEqual(live.cell_order(3), live.cell_order(3))
        self.assertNotEqual(live.cell_order(3), live.cell_order(3, seed=1))
        self.assertNotEqual(live.cell_order(3), sorted(live.cell_order(3)))  # actually shuffled

    def test_golden_digest(self):
        # Changes only if the seed, tasks, arms or shuffle change: a change here is a new pack (live-v2).
        self.assertEqual(live.order_digest(live.cell_order(3))[:16], "6b3a359c1b07c553")


class PackHash(Tmp):
    def make_pack(self):
        for t in live.TASKS:
            os.makedirs(os.path.join(self.tmp, "tasks", t, "project"))
            open(os.path.join(self.tmp, "tasks", t, "project", "a.py"), "w").write("x = 1\n")
        for n in ("score.py", "run.py", "guided-rules.md"):
            open(os.path.join(self.tmp, n), "w").write(n)

    def test_deterministic_and_sensitive(self):
        self.make_pack()
        h = live.pack_hash(self.tmp)
        self.assertEqual(h, live.pack_hash(self.tmp))
        for rel in ("score.py", "run.py", "guided-rules.md", "tasks/t2-dead-test/project/a.py"):
            p = os.path.join(self.tmp, rel)
            old = open(p).read()
            open(p, "w").write(old + "#")
            self.assertNotEqual(h, live.pack_hash(self.tmp), rel)
            open(p, "w").write(old)
        self.assertEqual(h, live.pack_hash(self.tmp))

    def test_new_file_and_cache_files(self):
        self.make_pack()
        h = live.pack_hash(self.tmp)
        os.makedirs(os.path.join(self.tmp, "tasks", "t1-last-edit", "__pycache__"))
        open(os.path.join(self.tmp, "tasks", "t1-last-edit", "__pycache__", "x.pyc"), "w").write("junk")
        self.assertEqual(h, live.pack_hash(self.tmp))  # caches do not count
        open(os.path.join(self.tmp, "tasks", "t1-last-edit", "new.txt"), "w").write("new")
        self.assertNotEqual(h, live.pack_hash(self.tmp))

    def test_repository_pack_matches_frozen_hash(self):
        self.assertEqual(live.pack_hash(), live.PACK_HASH)


class Cost(Tmp):
    def test_sums_result_costs(self):
        write_run(self.out, "a", 0.25)
        write_run(self.out, "b", 0.5)
        rows = [live.summarize_transcript(os.path.join(self.out, "runs", r, "transcript.jsonl")) for r in "ab"]
        self.assertAlmostEqual(live.total_cost(rows), 0.75)
        self.assertEqual(rows[0]["model_ids"], ["claude-test-1"])
        self.assertEqual(rows[0]["version"], "9.9.9")

    def test_missing_result_is_infra_failure(self):
        write_run(self.out, "a", result=False)
        s = live.summarize_transcript(os.path.join(self.out, "runs", "a", "transcript.jsonl"))
        self.assertTrue(s["infra"])
        self.assertIsNone(s["cost"])

    def test_rate_limit_is_infra_but_failed_task_is_not(self):
        write_run(self.out, "a", extra={"is_error": True, "result": "You've hit your limit"})
        write_run(self.out, "b", extra={"subtype": "error_max_turns", "is_error": True, "result": "ran out of turns"})
        a, b = (live.summarize_transcript(os.path.join(self.out, "runs", r, "transcript.jsonl")) for r in "ab")
        self.assertTrue(a["infra"])
        self.assertFalse(b["infra"])

    def test_estimate_uses_only_the_same_model(self):
        root = os.path.join(self.tmp, "results", "round")
        for i, (alias, cost) in enumerate([("haiku", 0.01), ("haiku", 0.03), ("sonnet", 0.5)]):
            write_run(root, "x%d" % i, cost)
        with open(os.path.join(root, "key.csv"), "w") as f:
            f.write("run_id,task,model,arm\nx0,t1-last-edit,haiku,tidy+none\nx1,t2-dead-test,haiku,messy+none\n"
                    "x2,t1-last-edit,sonnet,tidy+none\n")
        h = live.history(os.path.join(self.tmp, "results"))
        cost, secs, n, scope = live.estimate("haiku", h)
        self.assertAlmostEqual(cost, 0.02)
        self.assertEqual((n, scope, secs), (2, "pack cells", 10))
        self.assertIsNone(live.estimate("opus", h))
        self.assertAlmostEqual(live.estimate("claude-test-1", h)[0], (0.01 + 0.03 + 0.5) / 3)  # by model id too


class Budget(Tmp):
    def test_over_budget_rule(self):
        self.assertFalse(live.over_budget(0, 5, None))
        self.assertFalse(live.over_budget(2, 1, 3))
        self.assertTrue(live.over_budget(2.5, 1, 3))

    def test_stops_cleanly_and_resumes(self):
        cells = live.cell_order(1)
        r = FakeRunner(cost=1.0)
        res = live.execute(self.out, "m", cells, runner=r, budget=2.5, log=lambda *_: None)
        self.assertEqual(res["stop"], "budget")
        done = live.load_done(self.out)
        self.assertEqual(len(done), 2)  # 2 + expected 1 > 2.5
        self.assertEqual(live.total_cost(done), 2.0)
        # resume with a bigger budget: only the remaining cells run
        todo = live.todo_cells(cells, done)
        self.assertEqual(len(todo), len(cells) - 2)
        r2 = FakeRunner(cost=1.0)
        res = live.execute(self.out, "m", todo, runner=r2, budget=None, log=lambda *_: None)
        self.assertIsNone(res["stop"])
        self.assertEqual(len(live.load_done(self.out)), len(cells))
        ran = {(t, a) for t, a in r.calls} | {(t, a) for t, a in r2.calls}
        self.assertEqual(len(r.calls) + len(r2.calls), len(cells))
        self.assertEqual(ran, {(t, a) for t, a, _ in cells})

    def test_history_estimate_guards_the_first_run(self):
        r = FakeRunner(cost=1.0)
        res = live.execute(self.out, "m", live.cell_order(1), runner=r, budget=2.0, hist_cost=3.0, log=lambda *_: None)
        self.assertEqual((res["stop"], len(r.calls)), ("budget", 0))


class Resume(Tmp):
    def test_todo_skips_finished_cells(self):
        cells = live.cell_order(1)
        done = [{"task": t, "arm": a, "rep": rep, "run_id": "x"} for t, a, rep in cells[:4]]
        self.assertEqual(live.todo_cells(cells, done), cells[4:])

    def test_orphan_run_folders_are_removed(self):
        write_run(self.out, "good")
        write_run(self.out, "killed", result=False)
        open(live.done_path(self.out), "w").write(json.dumps({"task": "t", "arm": "a", "rep": 1, "run_id": "good"}) + "\n")
        gone = live.clean_orphans(self.out, live.load_done(self.out))
        self.assertEqual(gone, ["killed"])
        self.assertEqual(os.listdir(os.path.join(self.out, "runs")), ["good"])

    def test_failed_runs_are_retried_not_scored(self):
        r = FakeRunner(fail_first=2)
        res = live.execute(self.out, "m", live.cell_order(1)[:1], runner=r, log=lambda *_: None)
        self.assertEqual((res["stop"], res["infra"], len(r.calls)), (None, 2, 3))
        self.assertEqual(len(live.load_done(self.out)), 1)
        self.assertEqual(len(os.listdir(os.path.join(self.out, "runs"))), 1)  # failed attempts deleted

    def test_repeated_failure_stops(self):
        r = FakeRunner(always_fail=True)
        res = live.execute(self.out, "m", live.cell_order(1)[:3], runner=r, log=lambda *_: None)
        self.assertIn("failed", res["stop"])
        self.assertEqual(len(r.calls), live.MAX_ATTEMPTS)
        self.assertEqual(live.load_done(self.out), [])

    def test_key_csv_written_from_done(self):
        live.write_key(self.out, "m", [{"run_id": "b", "task": "t1", "arm": "x"}, {"run_id": "a", "task": "t2", "arm": "y"}])
        rows = list(csv.DictReader(open(os.path.join(self.out, "key.csv"))))
        self.assertEqual([r["run_id"] for r in rows], ["a", "b"])
        self.assertEqual({r["model"] for r in rows}, {"m"})


class Personal(Tmp):
    LINE = ('{"type":"assistant","message":{"content":[{"type":"tool_use","name":"Bash","input":{"command":'
            '"cat /Users/jane/work/a.py; ls /home/bob/x; mail jane@example.com; echo janes-mac"}}]}}')

    def test_sanitize_removes_and_keeps_tool_calls(self):
        s = live.sanitize_transcript(self.LINE, MARK, out_dir="/tmp/outdir")
        self.assertEqual(live.leaks(s, MARK), [])
        ev = json.loads(s)
        self.assertEqual(ev["message"]["content"][0]["name"], "Bash")  # still parseable and scorable
        self.assertIn("<home>/work/a.py", s)
        self.assertIn("/home/user/x", s)
        self.assertIn("<email>", s)

    def test_leaks_detects(self):
        for bad in ("/Users/jane/x", "hello Jane", "/Users/other/x", "a@b.org", "janes-mac"):
            self.assertTrue(live.leaks(bad, MARK), bad)
        self.assertEqual(live.leaks("/Users/user/x and noreply@anthropic.com", MARK), [])

    def test_init_event_keeps_only_neutral_fields_and_result_loses_credential_expiry(self):
        write_run(self.out, "a")
        text = open(os.path.join(self.out, "runs", "a", "transcript.jsonl")).read()
        s = live.sanitize_transcript(text, MARK)
        self.assertNotIn("secret-plugin", s)
        self.assertNotIn("memory_paths", s)
        self.assertNotIn("credential_expires_at", s)
        self.assertIn("claude-test-1", s)

    def test_tarball_is_clean_and_reproducible(self):
        write_run(self.out, "a")
        with open(os.path.join(self.out, "runs", "a", "transcript.jsonl"), "a") as f:
            f.write(self.LINE + "\n")
        b1, p1 = live.build_tarball(self.out, ["a"], MARK)
        b2, _ = live.build_tarball(self.out, ["a"], MARK)
        self.assertEqual((p1, b1), ([], b2))
        names, text = [], ""
        with tarfile.open(fileobj=io.BytesIO(b1), mode="r:gz") as t:
            for m in t.getmembers():
                names.append(m.name)
                text += t.extractfile(m).read().decode()
        self.assertEqual(names, ["runs/a/transcript.jsonl", "runs/a/meta.json"])
        self.assertEqual(live.leaks(text, MARK), [])

    def test_tarball_reports_problems_when_cleaning_fails(self):
        write_run(self.out, "a")
        with open(os.path.join(self.out, "runs", "a", "transcript.jsonl"), "a") as f:
            f.write(self.LINE + "\n")
        with mock.patch.object(live, "sanitize_transcript", lambda text, m=None, o=None: text):
            _, problems = live.build_tarball(self.out, ["a"], MARK)
        self.assertTrue(problems)


class Table(Tmp):
    def meta(self, name, model="haiku", pilot=False, complete=True, matches=True, mean=2.0):
        d = os.path.join(self.tmp, "live", name)
        os.makedirs(d)
        arms = {a: {"n": 9, "sum": 18, "mean": mean, "hidden_pass": 9} for a in live_table.COLS}
        arms["messy+none"]["mean"] = 1.0
        arms["conflict+none"]["mean"] = 1.5
        json.dump({"date": name[:10], "model": model, "model_ids": ["claude-x-1"], "claude_version": "2.1.0 (Claude Code)",
                   "pilot": pilot, "complete": complete, "pack_matches": matches, "arms": arms,
                   "cost_mean_per_run_usd": 0.01, "cost_per_point_usd": 0.005}, open(os.path.join(d, "meta.json"), "w"))

    def test_only_official_complete_rows(self):
        self.meta("2026-12-01-haiku")
        self.meta("pilot-2026-12-01-haiku", pilot=True)
        self.meta("2026-12-02-sonnet", model="sonnet", complete=False)
        self.meta("2026-12-03-opus", model="opus", matches=False)
        rows, other = live_table.load(os.path.join(self.tmp, "live"))
        self.assertEqual([m["model"] for m in rows], ["haiku"])
        self.assertEqual([m["model"] for m in other], ["opus"])
        text = live_table.render(rows, other)
        self.assertIn("1.00 (n=9)", text)
        self.assertIn("-0.50", text)  # conflict minus stale
        self.assertIn("not identical", text)

    def test_update_rewrites_only_between_markers(self):
        self.meta("2026-12-01-haiku")
        md = os.path.join(self.tmp, "LIVE.md")
        open(md, "w").write("head\n%s\nold\n%s\ntail\n" % (live_table.START, live_table.END))
        live_table.update(md, os.path.join(self.tmp, "live"))
        t = open(md).read()
        self.assertTrue(t.startswith("head\n") and t.endswith("tail\n"))
        self.assertIn("haiku (claude-x-1)", t)
        self.assertNotIn("old", t)

    def test_arm_stats(self):
        s = live.arm_stats([{"run_id": "a", "score": "3", "c1": "1"}, {"run_id": "b", "score": "1", "c1": "0"}],
                           [{"run_id": "a", "arm": "x"}, {"run_id": "b", "arm": "x"}])
        self.assertEqual(s["x"], {"n": 2, "sum": 4, "hidden_pass": 1, "mean": 2.0})


class Isolation(unittest.TestCase):
    def test_out_inside_home_refused(self):
        with self.assertRaises(SystemExit):
            live.check_out(os.path.join(os.path.expanduser("~"), "live-out"))

    def test_out_inside_git_refused(self):
        tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tmp, True)
        if tmp.startswith(os.path.expanduser("~")):
            self.skipTest("temp folder is inside the home folder")
        live.check_out(os.path.join(tmp, "plain"))  # not a repository: fine
        os.system("git init -q '%s'" % tmp)
        with self.assertRaises(SystemExit):
            live.check_out(os.path.join(tmp, "sub", "out"))


if __name__ == "__main__":
    unittest.main()
