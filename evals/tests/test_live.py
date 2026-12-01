"""Unit tests for the live yardstick (live.py, live_table.py). No model calls.
Run: python3 -m unittest discover -s evals/tests
"""
import csv, gzip, io, json, os, shutil, sys, tarfile, tempfile, unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import live, live_table  # noqa: E402

MARK = {"home": "/Users/jane", "user": "jane", "host": "janes-mac", "names": ["Jane", "Roe"], "full_names": ["Jane Roe"]}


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
        cost, secs, n, scope, ids = live.estimate("haiku", h)
        self.assertAlmostEqual(cost, 0.02)
        self.assertEqual((n, scope, secs, ids), (2, "pack cells", 10, ["claude-test-1"]))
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

    def test_drop_and_difference_values(self):
        arms = {"tidy+none": 2.9, "messy+none": 1.4, "messy+full": 1.5, "stale+none": 2.7, "conflict+none": 1.9}
        m = {"date": "2026-12-01", "model": "x", "claude_version": "2.1", "cost_mean_per_run_usd": 0.01, "cost_per_point_usd": 0.005,
             "arms": {a: {"n": 9, "sum": 0, "mean": v, "hidden_pass": 9} for a, v in arms.items()}}
        r = live_table.row(m)
        self.assertEqual(r[8], "1.50")    # tidy minus messy: positive means the mess costs points
        self.assertEqual(r[9], "-0.80")   # conflict minus stale: negative means the rule costs more
        self.assertEqual(r[3:8], ["2.90 (n=9)", "1.40 (n=9)", "1.50 (n=9)", "2.70 (n=9)", "1.90 (n=9)"])
        self.assertEqual((r[10], r[11]), ("$0.010", "$0.0050"))

    def test_run_number_and_hidden_interval_columns(self):
        self.meta("2026-12-01-haiku-2")
        rows, _ = live_table.load(os.path.join(self.tmp, "live"))
        rows[0]["run_number"] = 2
        self.assertEqual(live_table.row(rows[0])[0], "2026-12-01 (run 2)")
        self.assertEqual(live_table.hidden_cell(rows[0], "tidy+none"), "9/9 (70-100%)")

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


# ---------------------------------------------------------------- review round 1 (1 December 2026)

class Collision(Tmp):
    def test_result_folder_is_never_reused(self):
        root = os.path.join(self.tmp, "res")
        a, n1 = live.claim_result_dir(root, "2026-12-01", "haiku", False)
        open(os.path.join(a, "keep.txt"), "w").write("first")
        b, n2 = live.claim_result_dir(root, "2026-12-01", "haiku", False)
        c, n3 = live.claim_result_dir(root, "2026-12-01", "haiku", False)
        p, _ = live.claim_result_dir(root, "2026-12-01", "haiku", True)
        self.assertEqual([os.path.basename(x) for x in (a, b, c, p)],
                         ["2026-12-01-haiku", "2026-12-01-haiku-2", "2026-12-01-haiku-3", "pilot-2026-12-01-haiku"])
        self.assertEqual((n1, n2, n3), (1, 2, 3))
        self.assertEqual(open(os.path.join(a, "keep.txt")).read(), "first")

    def test_filed_work_folder_refuses_another_run(self):
        st = {"reps": 3, "model": "m", "pack_hash": "h", "filed_to": "evals/results/live/x"}
        with self.assertRaises(SystemExit):
            live.validate_resume(st, "m", 3, False, "h", "/tmp/o")


class ResumeRules(unittest.TestCase):
    def test_pilot_state_is_not_inherited_by_official_runs(self):
        st = {"reps": 1, "model": "m", "pack_hash": "h", "pilot": True}
        with self.assertRaises(SystemExit):
            live.validate_resume(st, "m", 1, False, "h", "/tmp/o")
        live.validate_resume(st, "m", 1, True, "h", "/tmp/o")  # resuming the pilot as a pilot is fine
        with self.assertRaises(SystemExit):
            live.validate_resume({"reps": 3, "model": "m", "pack_hash": "h", "pilot": False}, "m", 3, True, "h", "/tmp/o")

    def test_changed_pack_blocks_resume(self):
        with self.assertRaises(SystemExit):
            live.validate_resume({"reps": 3, "model": "m", "pack_hash": "old"}, "m", 3, False, "new", "/tmp/o")


class Jsonl(Tmp):
    def test_cut_last_line_is_dropped(self):
        p = live.done_path(self.out)
        open(p, "w").write('{"a": 1}\n{"a": 2}\n{"task": "t1')
        self.assertEqual(live.load_done(self.out), [{"a": 1}, {"a": 2}])
        self.assertEqual(open(p).read(), '{"a": 1}\n{"a": 2}\n')  # file repaired, next append is clean

    def test_broken_middle_line_is_an_error(self):
        open(live.done_path(self.out), "w").write('{"a": 1}\nnot json\n{"a": 3}\n')
        with self.assertRaises(ValueError):
            live.load_done(self.out)


class PackPerRun(Tmp):
    def test_rows_record_the_hash(self):
        live.execute(self.out, "m", live.cell_order(1)[:2], runner=FakeRunner(), hash_fn=lambda: "H", start_hash="H",
                     log=lambda *_: None)
        self.assertEqual({d["pack_hash"] for d in live.load_done(self.out)}, {"H"})

    def test_pack_change_mid_run_stops(self):
        calls = {"n": 0}

        def h():
            calls["n"] += 1
            return "H" if calls["n"] <= 4 else "X"  # 2 cells use 2 calls each, the 3rd cell sees X
        res = live.execute(self.out, "m", live.cell_order(1), runner=FakeRunner(), hash_fn=h, start_hash="H",
                           log=lambda *_: None)
        self.assertIn("pack changed", res["stop"])
        self.assertEqual(len(live.load_done(self.out)), 2)

    def test_pack_change_during_a_run_is_recorded_and_stops(self):
        seq = iter(["H", "X", "X", "X"])  # before: H, after the run: X
        res = live.execute(self.out, "m", live.cell_order(1), runner=FakeRunner(), hash_fn=lambda: next(seq),
                           start_hash="H", log=lambda *_: None)
        self.assertIn("pack changed", res["stop"])
        self.assertEqual([d["pack_hash"] for d in live.load_done(self.out)], ["X"])


def fake_scores(done, pts=2, c1=1):
    arm = {d["run_id"]: d["arm"] for d in done}
    return ([{"run_id": d["run_id"], "score": str(pts), "c1": str(c1)} for d in done],
            [{"run_id": r, "arm": a} for r, a in arm.items()])


def fake_done(reps=1, cost=0.3, h=None):
    return [{"task": t, "arm": a, "rep": r, "run_id": "r%02d" % i, "cost": cost, "seconds": 10, "model_ids": ["claude-x-1"],
             "version": "9", "attempts": 1, "retries": [], "pack_hash": h or live.PACK_HASH}
            for i, (t, a, r) in enumerate(live.cell_order(reps))]


STATE = {"reps": 1, "pack_hash": live.PACK_HASH, "claude_version": "9.9", "date": "2026-12-01", "seed": 1, "order_sha256": "x"}


class BuildMeta(unittest.TestCase):
    def meta(self, done, failed=(), pts=2):
        s, k = fake_scores(done, pts)
        return live.build_meta(STATE, "m", done, list(failed), s, k, False, "sanitized", "/x/2026-12-01-m", 1)

    def test_complete_flag(self):
        done = fake_done()
        self.assertTrue(self.meta(done)["complete"])
        self.assertFalse(self.meta(done[:-1])["complete"])
        dup = done[:-1] + [dict(done[0], run_id="rdup")]  # right count, one cell twice, one missing
        self.assertFalse(self.meta(dup)["complete"])
        self.assertEqual(self.meta(done)["runs_expected"], 15)

    def test_cost_per_point_divides_by_score_points(self):
        m = self.meta(fake_done(cost=0.3), pts=2)  # 15 runs: $4.50 for 30 points
        self.assertAlmostEqual(m["cost_total_usd"], 4.5)
        self.assertAlmostEqual(m["cost_mean_per_run_usd"], 0.3)
        self.assertAlmostEqual(m["cost_per_point_usd"], 0.15)
        self.assertIsNone(self.meta(fake_done(), pts=0)["cost_per_point_usd"])

    def test_pack_hashes(self):
        done = fake_done()
        self.assertTrue(self.meta(done)["pack_matches"])
        mixed = [dict(d) for d in done]
        mixed[3]["pack_hash"] = "other"
        m = self.meta(mixed)
        self.assertEqual((m["pack_matches"], m["pack_mixed"]), (False, True))
        unknown = [dict(d) for d in done]
        del unknown[0]["pack_hash"]
        self.assertFalse(self.meta(unknown)["pack_matches"])

    def test_retries_and_failed_attempts_are_visible(self):
        done = fake_done()
        done[0] = dict(done[0], attempts=3, retries=["timeout", "no_result"])
        done[1] = dict(done[1], attempts=3, retries=["timeout", "timeout"], timeout_kept=True)
        m = self.meta(done, failed=[{"cost": 1.5}, {"cost": None}])
        self.assertEqual((m["retries_total"], m["cells_with_retries"], m["timeouts_kept_and_scored"]), (4, 2, 1))
        self.assertEqual(m["retries_by_reason"], {"timeout": 3, "no_result": 1})
        self.assertEqual((m["failed_attempts"], m["cost_failed_attempts_usd"]), (2, 1.5))


class RerunRules(Tmp):
    def test_failed_attempt_cost_counts_toward_the_budget(self):
        class R(FakeRunner):
            def __call__(s, task, arm, model, out):
                s.calls.append((task, arm))
                s.n += 1
                rid = "r%03d" % s.n
                if len(s.calls) == 1:  # first attempt: API error that still cost $5
                    write_run(out, rid, 5.0, extra={"api_error_status": 500, "is_error": True})
                else:
                    write_run(out, rid, 1.0)
                return {"run_id": rid, "status": 0}
        res = live.execute(self.out, "m", live.cell_order(1), runner=R(), budget=5.5, log=lambda *_: None)
        self.assertEqual(res["stop"], "budget")
        self.assertEqual(len(live.load_done(self.out)), 1)  # 5 (failed) + 1 + expected 1 > 5.5
        self.assertEqual(live.total_cost(live.load_failed(self.out)), 5.0)

    def test_timeouts_are_rerun_then_kept_and_scored(self):
        class R(FakeRunner):
            def __call__(s, task, arm, model, out):
                s.calls.append((task, arm))
                s.n += 1
                rid = "r%03d" % s.n
                write_run(out, rid, result=False)
                return {"run_id": rid, "status": "timeout"}
        r = R()
        res = live.execute(self.out, "m", live.cell_order(1)[:1], runner=r, log=lambda *_: None)
        self.assertIsNone(res["stop"])
        row = live.load_done(self.out)[0]
        self.assertEqual((row["attempts"], row["retries"], row["timeout_kept"]), (3, ["timeout", "timeout"], True))
        self.assertEqual(len(r.calls), live.MAX_ATTEMPTS)
        self.assertEqual([f["reason"] for f in live.load_failed(self.out)], ["timeout", "timeout"])

    def test_reasons_are_recorded_per_retry(self):
        class R(FakeRunner):
            def __call__(s, task, arm, model, out):
                s.calls.append((task, arm))
                s.n += 1
                rid = "r%03d" % s.n
                k = len(s.calls)
                if k == 1:
                    write_run(out, rid, extra={"api_error_status": 529, "is_error": True})
                elif k == 2:
                    write_run(out, rid, result=False)
                else:
                    write_run(out, rid)
                return {"run_id": rid, "status": 0}
        live.execute(self.out, "m", live.cell_order(1)[:1], runner=R(), log=lambda *_: None)
        row = live.load_done(self.out)[0]
        self.assertEqual((row["attempts"], row["retries"]), (3, ["api_error", "no_result"]))


class EstimateNote(unittest.TestCase):
    def test_alias_estimate_says_so(self):
        est = (0.02, 10, 2, "pack cells", ["claude-test-1"])
        self.assertIn("alias", live.fmt_estimate(est, 45, 1, "opus")[0])
        self.assertNotIn("alias", live.fmt_estimate(est, 45, 1, "claude-test-1")[0])


class PrivacyPatterns(unittest.TestCase):
    CASES = {
        "anthropic key": "key sk-ant-api03-AbCdEf123456_xyz",
        "github token": "token ghp_" + "a1B2c3D4e5" * 4,
        "github pat": "github_pat_11ABCDEFG0123456789_abcdefghijklmnopqrst",
        "aws key": "AKIAIOSFODNN7EXAMPLE",
        "ipv4": "ssh 192.168.1.20 and 10.0.0.5",
        "ipv6 full": "addr 2001:db8:0:0:0:0:0:1 end",
        "ipv6 short": "addr fe80::1 end",
        "volume": "cp x /Volumes/MyDisk/secret/y",
        "name pair": "written by Jane Roe today",
        "surname alone": "mail to roe",
        "long token": "Authorization: A1b2C3d4E5f6G7h8I9j0K1l2M3n4O5p6Q7r8S9t0U1v2",
    }

    def test_every_pattern_is_cleaned_and_detected(self):
        for name, text in self.CASES.items():
            self.assertTrue(live.leaks(text, MARK), "leaks() missed: " + name)
            clean = live.sanitize_text(text, MARK)
            self.assertEqual(live.leaks(clean, MARK), [], "left over after cleaning: %s -> %s" % (name, clean))
            self.assertNotEqual(clean, text, name)

    def test_harmless_text_is_untouched(self):
        for ok in ("version 2.1.318 at 11:15:30", "std::string and a:b:c", "claude-haiku-5-5 toolu_01DNFMMnRzu3qdqPgkA2zDyu",
                   "sha " + "ab12" * 16, "id 5a580ed2-cbf5-4a73-892e-f5936eb9d02e", "path /Volumes/volume/x and /Users/user/x",
                   "mail noreply@anthropic.com", "frequency 127.0.0.1x"):
            self.assertEqual(live.leaks(ok, MARK), [], ok)
        self.assertEqual(live.sanitize_text("sha " + "ab12" * 16, MARK), "sha " + "ab12" * 16)

    def test_surname_hidden_in_the_account_name_is_found(self):
        with mock.patch.object(live, "full_names", lambda: ["Eray Yartunç"]), \
                mock.patch.object(live.getpass, "getuser", lambda: "erayyartunc"):
            m = live.personal_markers()
        for x in ("Eray", "Yartunç", "Yartunc", "yartunc"):
            self.assertIn(x, m["names"])
        clean = live.sanitize_text("by Eray Yartunç, Yartunc and yartunc", m)
        self.assertEqual(live.leaks(clean, m), [])
        self.assertNotIn("artun", clean.lower())


class FinalizeEndToEnd(Tmp):
    """finalize with the real score.py and report.py on 15 untouched copies of the task projects."""

    def make(self):
        done = []
        for i, (task, arm, rep) in enumerate(live.cell_order(1)):
            rid = "r%02d" % i
            write_run(self.out, rid, 0.2)
            shutil.copytree(os.path.join(live.HERE, "tasks", task, "project"), os.path.join(self.out, "runs", rid, "work"))
            json.dump({"task": task, "overlay": "", "seconds": 5}, open(os.path.join(self.out, "runs", rid, "meta.json"), "w"))
            done.append({"task": task, "arm": arm, "rep": rep, "run_id": rid, "cost": 0.2, "seconds": 5, "model_ids": ["claude-test-1"],
                         "version": "9.9.9", "attempts": 1, "retries": [], "pack_hash": live.PACK_HASH})
        live.write_key(self.out, "m", done)
        return done

    def test_second_filing_never_overwrites_the_first(self):
        done = self.make()
        res = os.path.join(self.tmp, "res")
        first = live.finalize(self.out, "m", dict(STATE), done, res, log=lambda *_: None)
        meta1 = open(os.path.join(first, "meta.json")).read()
        second = live.finalize(self.out, "m", dict(STATE), done, res, log=lambda *_: None)
        self.assertNotEqual(first, second)
        self.assertTrue(second.endswith("-2"))
        self.assertEqual(open(os.path.join(first, "meta.json")).read(), meta1)
        m = json.loads(open(os.path.join(second, "meta.json")).read())
        self.assertEqual((m["runs"], m["complete"], m["pack_matches"], m["run_number"]), (15, True, True, 2))
        self.assertEqual(m["transcripts"], "sanitized")
        for n in ("scores.csv", "key.csv", "table.md", "transcripts.tar.gz"):
            self.assertTrue(os.path.exists(os.path.join(second, n)), n)
        with tarfile.open(os.path.join(second, "transcripts.tar.gz")) as tf:
            self.assertEqual(len(tf.getnames()), 30)


if __name__ == "__main__":
    unittest.main()
