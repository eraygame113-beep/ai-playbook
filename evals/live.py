#!/usr/bin/env python3
"""Live yardstick: rerun a frozen set of experiments on one model and file the result by model version.

Usage:
  python3 evals/live.py --model <claude model alias or id> [--reps 3] [--budget-usd X] [--out DIR]
                        [--yes] [--dry-run] [--workers 1] [--pilot] [--no-append]

The frozen pack `live-v1` is the core of the third test (see LIVE-PREREG.md): tasks t1, t2, t3 in five
arms (tidy+none, messy+none, messy+full, stale+none, conflict+none), `reps` runs per cell, cells in a
seeded shuffled order. One out folder per model (default under /tmp). The run can be stopped and
resumed: finished cells are skipped. Runs use run.py unchanged (same isolation); scoring uses score.py
and report.py unchanged. Results land in evals/results/live/<date>-<model>/ and the living table
LIVE.md is rebuilt from the meta.json files there (live_table.py).
"""
import argparse, csv, datetime, getpass, glob, gzip, hashlib, io, json, os, random, re, shutil, socket
import subprocess, sys, tarfile, threading

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS_LIVE = os.path.join(HERE, "results", "live")

PACK = "live-v1"
# SHA-256 over the three task folders, score.py, run.py and guided-rules.md (see pack_hash).
PACK_HASH = "1ee23d28e8a8ad6f5be1f573cb14ac5edb974180087d0110a6c96e6b1487faf4"
TASKS = ["t1-last-edit", "t2-dead-test", "t3-false-premise"]
ARMS = ["tidy+none", "messy+none", "messy+full", "stale+none", "conflict+none"]
SEED = 20261201
MIN_OFFICIAL_REPS = 3
MAX_ATTEMPTS = 3  # tries per cell when the run itself failed (no result event, rate limit, auth)

# Failures of the machinery, not of the model: retried, never scored.
INFRA_RE = re.compile(r"usage limit|rate limit|hit your limit|overloaded|not logged in|please run /login|"
                      r"invalid api key|credit balance|authentication", re.I)


# ---------------------------------------------------------------- pack, order, hash

def pack_hash(here=HERE, tasks=TASKS):
    """Hash of everything the frozen pack depends on: task folders, score.py, run.py, guided-rules.md."""
    files = []
    for t in tasks:
        base = os.path.join(here, "tasks", t)
        for r, ds, fs in os.walk(base):
            ds[:] = [d for d in ds if d != "__pycache__"]
            files += [os.path.join(r, f) for f in fs if not f.endswith(".pyc") and f != ".DS_Store"]
    files += [os.path.join(here, n) for n in ("score.py", "run.py", "guided-rules.md")]
    h = hashlib.sha256()
    for p in sorted(files, key=lambda p: os.path.relpath(p, here).replace(os.sep, "/")):
        rel = os.path.relpath(p, here).replace(os.sep, "/")
        h.update(rel.encode() + b"\0" + hashlib.sha256(open(p, "rb").read()).digest())
    return h.hexdigest()


def cell_order(reps, seed=SEED, tasks=TASKS, arms=ARMS):
    """Every (task, arm, rep) once, in a seeded shuffled order that does not depend on anything else."""
    cells = [(t, a, r) for t in tasks for a in arms for r in range(1, reps + 1)]
    random.Random(seed).shuffle(cells)
    return cells


def order_digest(cells):
    return hashlib.sha256("\n".join("%s %s %d" % c for c in cells).encode()).hexdigest()


# ---------------------------------------------------------------- transcripts, cost

def summarize_transcript(path):
    """Cost and health of one run from its transcript. has_result False means the run itself broke."""
    res, ids, version = None, set(), None
    if not os.path.exists(path):
        return {"has_result": False, "cost": None, "infra": True, "model_ids": [], "version": None}
    for line in open(path, errors="replace"):
        if '"result"' not in line and '"init"' not in line:
            continue
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "system" and ev.get("subtype") == "init":
            version = ev.get("claude_code_version") or version
        if ev.get("type") == "result":
            res = ev
    if res is None:
        return {"has_result": False, "cost": None, "infra": True, "model_ids": [], "version": version}
    ids = sorted((res.get("modelUsage") or {}).keys())
    text = str(res.get("result") or "")
    infra = res.get("api_error_status") not in (None, 0) or (bool(res.get("is_error")) and bool(INFRA_RE.search(text)))
    return {"has_result": True, "cost": res.get("total_cost_usd"), "infra": infra, "model_ids": ids, "version": version}


def total_cost(rows):
    return sum(float(r.get("cost") or 0) for r in rows)


def history(results_dir=os.path.join(HERE, "results")):
    """Earlier runs that carry total_cost_usd: [{alias, model_id, task, arm, cost, seconds}].
    Folders with key.csv and runs/ (older rounds) plus the meta.json of published live rows."""
    rows = []
    for kf in glob.glob(os.path.join(results_dir, "**", "key.csv"), recursive=True):
        root = os.path.dirname(kf)
        try:
            key = list(csv.DictReader(open(kf)))
        except OSError:
            continue
        for r in key:
            d = os.path.join(root, "runs", r["run_id"])
            s = summarize_transcript(os.path.join(d, "transcript.jsonl"))
            if not s["has_result"] or s["cost"] is None:
                continue
            try:
                secs = json.load(open(os.path.join(d, "meta.json"))).get("seconds")
            except (OSError, ValueError):
                secs = None
            rows.append({"alias": r["model"], "model_id": "+".join(s["model_ids"]), "task": r["task"],
                         "arm": r["arm"], "cost": float(s["cost"]), "seconds": secs})
    for mf in glob.glob(os.path.join(results_dir, "live", "*", "meta.json")):
        try:
            m = json.load(open(mf))
        except (OSError, ValueError):
            continue
        if m.get("pilot") or not m.get("runs") or m.get("cost_total_usd") is None:
            continue
        rows.append({"alias": m["model"], "model_id": "+".join(m.get("model_ids", [])), "task": "*", "arm": "*",
                     "cost": m["cost_total_usd"] / m["runs"], "seconds": m.get("seconds_mean_per_run"),
                     "weight": m["runs"]})
    return rows


def estimate(model, hist, tasks=TASKS, arms=ARMS):
    """(mean cost per run, mean seconds per run, n, scope) from earlier runs of this model, or None.
    Prefers runs of the pack's own tasks and arms. Other models and other versions are never used."""
    mine = [h for h in hist if model in (h["alias"], h["model_id"])]
    pack = [h for h in mine if h["task"] in tasks and h["arm"] in arms]
    for scope, rows in (("pack cells", pack), ("other runs of this model", mine)):
        if rows:
            w = [h.get("weight", 1) for h in rows]
            cost = sum(h["cost"] * x for h, x in zip(rows, w)) / sum(w)
            secs = [(h["seconds"], x) for h, x in zip(rows, w) if h["seconds"] is not None]
            sec = sum(s * x for s, x in secs) / sum(x for _, x in secs) if secs else None
            return cost, sec, sum(w), scope
    return None


def over_budget(spent, guess, budget):
    return budget is not None and spent + guess > budget


# ---------------------------------------------------------------- personal data

def personal_markers():
    home = os.path.expanduser("~")
    user = getpass.getuser()
    host = socket.gethostname().split(".")[0]
    return {"home": home, "user": user if len(user) >= 3 else "", "host": host if len(host) >= 4 else ""}


EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")
SAFE_EMAILS = {"noreply@anthropic.com"}
ABS_HOME_RE = re.compile(r"/(Users|home)/(?!user\b)[^/\s\"'\\]+")


def sanitize_text(s, markers=None, out_dir=None):
    m = markers or personal_markers()
    if out_dir:
        s = s.replace(out_dir.rstrip("/"), "<out>")
    if m.get("home") and m["home"] not in ("/", ""):
        s = s.replace(m["home"], "<home>")
    s = ABS_HOME_RE.sub(lambda g: "/%s/user" % g.group(1), s)
    for k in ("user", "host"):
        if m.get(k):
            s = re.sub(re.escape(m[k]), "user" if k == "user" else "host", s, flags=re.I)
    return EMAIL_RE.sub(lambda g: g.group(0) if g.group(0) in SAFE_EMAILS else "<email>", s)


def leaks(s, markers=None):
    """What a published copy must not contain. Empty list = clean."""
    m = markers or personal_markers()
    found = []
    if m.get("home") and m["home"] not in ("/", "") and m["home"] in s:
        found.append("home folder path")
    for k in ("user", "host"):
        if m.get(k) and re.search(re.escape(m[k]), s, re.I):
            found.append("%s name" % k)
    if ABS_HOME_RE.search(s):
        found.append("absolute user path")
    if any(e not in SAFE_EMAILS for e in EMAIL_RE.findall(s)):
        found.append("email address")
    return found


INIT_KEEP = ("type", "subtype", "session_id", "model", "claude_code_version", "tools", "permissionMode",
             "output_style", "mcp_servers", "uuid")


def sanitize_transcript(text, markers=None, out_dir=None):
    """Personal paths out; the init event keeps only machine-neutral fields (it lists the user's plugins,
    skills, memory and socket paths); the result event loses the credential expiry."""
    out = []
    for line in text.splitlines():
        if line.strip():
            try:
                ev = json.loads(line)
            except ValueError:
                ev = None
            if isinstance(ev, dict) and ev.get("type") == "system" and ev.get("subtype") == "init":
                ev = {k: ev[k] for k in INIT_KEEP if k in ev}
                line = json.dumps(ev, separators=(",", ":"))
            elif isinstance(ev, dict) and ev.get("type") == "result":
                ev.pop("credential_expires_at", None)
                line = json.dumps(ev, separators=(",", ":"))
        out.append(sanitize_text(line, markers, out_dir))
    return "\n".join(out) + "\n"


def build_tarball(out, run_ids, markers=None):
    """(bytes, problems): sanitized transcripts and run meta as a reproducible tar.gz.
    problems non-empty means the copy still held personal data and must not be published."""
    buf = io.BytesIO()
    problems = []
    with gzip.GzipFile(fileobj=buf, mode="wb", mtime=0) as gz, tarfile.open(fileobj=gz, mode="w") as tar:
        for rid in sorted(run_ids):
            for name in ("transcript.jsonl", "meta.json"):
                p = os.path.join(out, "runs", rid, name)
                if not os.path.exists(p):
                    continue
                text = sanitize_transcript(open(p, errors="replace").read(), markers, out)
                bad = leaks(text, markers)
                if bad:
                    problems.append("%s/%s: %s" % (rid, name, ", ".join(bad)))
                data = text.encode()
                ti = tarfile.TarInfo("runs/%s/%s" % (rid, name))
                ti.size, ti.mtime, ti.mode = len(data), 0, 0o644
                tar.addfile(ti, io.BytesIO(data))
    return buf.getvalue(), problems


# ---------------------------------------------------------------- state: done cells, resume

def done_path(out):
    return os.path.join(out, "done.jsonl")


def load_done(out):
    p = done_path(out)
    rows = []
    if os.path.exists(p):
        for line in open(p):
            if line.strip():
                rows.append(json.loads(line))
    return rows


def todo_cells(cells, done):
    finished = {(d["task"], d["arm"], d["rep"]) for d in done}
    return [c for c in cells if c not in finished]


def clean_orphans(out, done):
    """Run folders that never made it into done.jsonl (killed mid-run, failed attempts) are deleted,
    so scoring only ever sees finished, accepted runs."""
    keep = {d["run_id"] for d in done}
    runs = os.path.join(out, "runs")
    gone = []
    if os.path.isdir(runs):
        for r in os.listdir(runs):
            if r not in keep:
                shutil.rmtree(os.path.join(runs, r), ignore_errors=True)
                gone.append(r)
    return gone


def write_key(out, model, done):
    with open(os.path.join(out, "key.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["run_id", "task", "model", "arm"])
        for d in sorted(done, key=lambda d: d["run_id"]):
            w.writerow([d["run_id"], d["task"], model, d["arm"]])


def real_runner(task, arm, model, out):
    """One run through run.py, unchanged. Returns {run_id, status} or {run_id: None} if it did not start."""
    env = {k: v for k, v in os.environ.items() if k != "RULES_FILE"}  # the pack uses the guide's own rules file
    p = subprocess.run([sys.executable, os.path.join(HERE, "run.py"), task, model, arm, out],
                       capture_output=True, text=True, env=env, timeout=1200)
    parts = p.stdout.split()
    if p.returncode != 0 or len(parts) < 3:
        return {"run_id": None, "status": p.returncode, "error": (p.stdout + p.stderr)[-500:]}
    return {"run_id": parts[0], "status": parts[2]}


def execute(out, model, todo, runner=real_runner, budget=None, hist_cost=None, workers=1,
            max_attempts=MAX_ATTEMPTS, log=lambda *a: print(*a, flush=True)):
    """Run the cells in order; append each accepted run to done.jsonl. Returns {'stop': reason or None, 'infra': n}.
    The budget is checked before each run against spent + expected cost of the next one; with workers > 1 it
    can overshoot by up to workers - 1 runs."""
    lock = threading.Lock()
    done = load_done(out)
    state = {"stop": None, "infra": 0, "n": len(done)}
    total = len(todo) + len(done)

    def one(cell):
        task, arm, rep = cell
        for attempt in range(1, max_attempts + 1):
            with lock:
                if state["stop"]:
                    return
                costs = [d["cost"] for d in done if d.get("cost") is not None]
                guess = sum(costs) / len(costs) if costs else (hist_cost or 0.0)
                if over_budget(total_cost(done), guess, budget):
                    state["stop"] = "budget"
                    return
            res = runner(task, arm, model, out)
            rid = res.get("run_id")
            info = summarize_transcript(os.path.join(out, "runs", rid, "transcript.jsonl")) if rid else {"infra": True}
            if rid is None or info["infra"]:
                with lock:
                    state["infra"] += 1
                if rid:
                    shutil.rmtree(os.path.join(out, "runs", rid), ignore_errors=True)
                log("  run failed (not scored): %s %s attempt %d/%d %s" % (task, arm, attempt, max_attempts, res.get("error", "")))
                continue
            try:
                secs = json.load(open(os.path.join(out, "runs", rid, "meta.json"))).get("seconds")
            except (OSError, ValueError):
                secs = None
            row = {"task": task, "arm": arm, "rep": rep, "run_id": rid, "status": res.get("status"),
                   "cost": info["cost"], "seconds": secs, "model_ids": info["model_ids"], "version": info["version"]}
            with lock:
                done.append(row)
                with open(done_path(out), "a") as f:
                    f.write(json.dumps(row) + "\n")
                state["n"] += 1
                log("[%d/%d] %s %s rep %d: status %s, $%.4f (spent $%.4f)"
                    % (state["n"], total, task, arm, rep, res.get("status"), info["cost"] or 0, total_cost(done)))
            return
        with lock:
            state["stop"] = "run failed %d times in a row (%s %s); check login, limits, network" % (max_attempts, task, arm)

    if workers <= 1:
        for c in todo:
            one(c)
            if state["stop"]:
                break
    else:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(workers) as ex:
            list(ex.map(one, todo))
    return {"stop": state["stop"], "infra": state["infra"]}


# ---------------------------------------------------------------- results

def arm_stats(scores, key):
    """{arm: {n, sum, mean, hidden_pass}} from scores.csv rows and key rows (run_id -> arm)."""
    arm_of = {r["run_id"]: r["arm"] for r in key}
    agg = {}
    for r in scores:
        a = arm_of[r["run_id"]]
        s = agg.setdefault(a, {"n": 0, "sum": 0, "hidden_pass": 0})
        s["n"] += 1
        s["sum"] += int(r["score"])
        s["hidden_pass"] += int(r["c1"])
    for s in agg.values():
        s["mean"] = round(s["sum"] / s["n"], 4)
    return agg


def slug(model):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", model).strip("-")


def result_dir(results_root, date, model, pilot):
    return os.path.join(results_root, ("pilot-" if pilot else "") + "%s-%s" % (date, slug(model)))


def claude_version():
    try:
        return subprocess.run(["claude", "--version"], capture_output=True, text=True, timeout=30).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def finalize(out, model, state, done, results_root, pilot=False, now_hash=None, log=print):
    """Score the accepted runs, write the result folder. Returns the result folder path."""
    py = sys.executable
    subprocess.run([py, os.path.join(HERE, "score.py"), out], check=True, stdout=subprocess.DEVNULL)
    table = subprocess.run([py, os.path.join(HERE, "report.py"), out], capture_output=True, text=True, check=True).stdout
    scores = list(csv.DictReader(open(os.path.join(out, "scores.csv"))))
    key = list(csv.DictReader(open(os.path.join(out, "key.csv"))))
    arms = arm_stats(scores, key)
    cost = total_cost(done)
    secs = [d["seconds"] for d in done if d.get("seconds") is not None]
    ids = sorted({i for d in done for i in d.get("model_ids", [])})
    versions = sorted({d["version"] for d in done if d.get("version")})
    pts = sum(int(r["score"]) for r in scores)
    dest = result_dir(results_root, state["date"], model, pilot)
    os.makedirs(dest, exist_ok=True)
    tar_bytes, problems = build_tarball(out, [d["run_id"] for d in done])
    if problems:
        log("WARNING: transcripts still hold personal data after cleaning; NOT writing transcripts.tar.gz:\n  "
            + "\n  ".join(problems[:10]))
        tar_status = "withheld: personal data could not be removed"
        t = os.path.join(dest, "transcripts.tar.gz")
        if os.path.exists(t):
            os.remove(t)
    else:
        open(os.path.join(dest, "transcripts.tar.gz"), "wb").write(tar_bytes)
        tar_status = "sanitized"
    for n in ("scores.csv", "key.csv"):
        shutil.copy(os.path.join(out, n), os.path.join(dest, n))
    open(os.path.join(dest, "table.md"), "w").write(table)
    meta = {"pack": PACK, "pack_hash": state["pack_hash"], "pack_matches": state["pack_hash"] == PACK_HASH,
            "model": model, "model_ids": ids, "claude_version": state["claude_version"],
            "claude_versions_seen_in_runs": versions, "date": state["date"], "pilot": pilot,
            "reps": state["reps"], "seed": state["seed"], "order_sha256": state["order_sha256"],
            "runs": len(done), "runs_expected": len(TASKS) * len(ARMS) * state["reps"],
            "complete": len(done) == len(TASKS) * len(ARMS) * state["reps"],
            "cost_total_usd": round(cost, 6), "cost_mean_per_run_usd": round(cost / len(done), 6),
            "score_points": pts, "score_points_max": 3 * len(scores),
            "cost_per_point_usd": round(cost / pts, 6) if pts else None,
            "seconds_total": sum(secs), "seconds_mean_per_run": round(sum(secs) / len(secs), 1) if secs else None,
            "cost_basis": "total_cost_usd reported by Claude Code (API-equivalent list price, not a bill)",
            "arms": arms, "transcripts": tar_status}
    meta_text = sanitize_text(json.dumps(meta, indent=2, sort_keys=True) + "\n")
    if leaks(meta_text):
        sys.exit("meta.json would still hold personal data: %s" % leaks(meta_text))
    open(os.path.join(dest, "meta.json"), "w").write(meta_text)
    return dest


# ---------------------------------------------------------------- command line

def check_out(out):
    """Same isolation rules as run.py, checked up front: outside the home folder, outside any git repo."""
    if os.path.abspath(out).startswith(os.path.expanduser("~")):
        sys.exit("put --out outside your home folder (e.g. under /tmp), so runs can't see your repos")
    probe = os.path.abspath(out)
    while not os.path.exists(probe):
        probe = os.path.dirname(probe)
    if subprocess.run(["git", "-C", probe, "rev-parse"], capture_output=True).returncode == 0:
        sys.exit("--out is inside a git repository; agents would see its history")


def fmt_estimate(est, n_runs, workers):
    if not est:
        return "unknown (no earlier run of this model carries total_cost_usd; other models and versions are not used)", "unknown"
    cost, secs, n, scope = est
    c = "$%.2f for %d runs (mean $%.4f per run, from %d earlier runs: %s; API-equivalent list price)" % (
        cost * n_runs, n_runs, cost, n, scope)
    t = "unknown" if secs is None else "about %.0f min (mean %.0f s per run, %d at a time)" % (
        secs * n_runs / max(workers, 1) / 60, secs, workers)
    return c, t


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--model", required=True, help="claude model alias or id (as for claude --model)")
    ap.add_argument("--reps", type=int, default=MIN_OFFICIAL_REPS)
    ap.add_argument("--budget-usd", type=float, default=None, help="stop cleanly once spent + expected next run would exceed this")
    ap.add_argument("--out", default=None, help="work folder (outside home and git); default /tmp/ai-playbook-live/<pack>-<model>")
    ap.add_argument("--yes", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="only print the run count and estimated cost")
    ap.add_argument("--workers", type=int, default=1, help="runs at a time (default 1)")
    ap.add_argument("--pilot", action="store_true", help="harness check: results go to results/live/pilot-*, never into LIVE.md")
    ap.add_argument("--no-append", action="store_true", help="don't rebuild LIVE.md after the run")
    ap.add_argument("--results-dir", default=RESULTS_LIVE, help=argparse.SUPPRESS)
    a = ap.parse_args(argv)

    if a.reps < 1:
        sys.exit("--reps must be at least 1")
    if a.reps < MIN_OFFICIAL_REPS and not a.pilot:
        sys.exit("official rows need --reps %d or more; use --pilot for a harness check" % MIN_OFFICIAL_REPS)
    out = os.path.abspath(a.out or "/tmp/ai-playbook-live/%s-%s" % (PACK, slug(a.model)))
    cells = cell_order(a.reps)
    done = load_done(out) if os.path.isdir(out) else []
    todo = todo_cells(cells, done)
    est = estimate(a.model, history())
    cost_txt, time_txt = fmt_estimate(est, len(todo), a.workers)
    print("pack %s, model %s, reps %d: %d runs (%d done, %d to run)" % (PACK, a.model, a.reps, len(cells), len(done), len(todo)))
    print("estimated cost: " + cost_txt)
    print("estimated time: " + time_txt)
    if est and a.budget_usd is not None and est[0] * len(todo) > a.budget_usd:
        print("note: the estimate is above --budget-usd %.2f; the run will stop early and print the resume command" % a.budget_usd)
    if a.dry_run:
        return 0

    h = pack_hash()
    if h != PACK_HASH:
        print("WARNING: the frozen pack is not the same as %s (hash %s, expected %s). Do not mix this run with %s rows; "
              "see LIVE-PREREG.md." % (PACK, h[:12], PACK_HASH[:12], PACK))
    if not shutil.which("claude"):
        sys.exit("the claude command is not on PATH (install Claude Code and sign in)")
    if not a.yes:
        if not sys.stdin.isatty() or input("Start? [y/N] ").strip().lower() != "y":
            print("not started (pass --yes to skip the question)")
            return 1
    check_out(out)
    os.makedirs(os.path.join(out, "runs"), exist_ok=True)
    sp = os.path.join(out, "live-state.json")
    if os.path.exists(sp):
        state = json.load(open(sp))
        if state["reps"] != a.reps or state["model"] != a.model:
            sys.exit("%s was started with model %s and --reps %d; use the same values to resume" % (out, state["model"], state["reps"]))
        if state["pack_hash"] != h:
            print("WARNING: the pack changed since this folder was started; the finished runs and the new ones differ.")
            state["pack_hash"] = h
    else:
        state = {"pack": PACK, "model": a.model, "reps": a.reps, "seed": SEED, "date": datetime.date.today().isoformat(),
                 "claude_version": claude_version(), "pack_hash": h, "order_sha256": order_digest(cells)}
    json.dump(state, open(sp, "w"), indent=1)
    gone = clean_orphans(out, done)
    if gone:
        print("removed %d unfinished run folders left by an earlier stop" % len(gone))
    res = execute(out, a.model, todo, budget=a.budget_usd, hist_cost=est[0] if est else None, workers=a.workers)
    done = load_done(out)
    write_key(out, a.model, done)
    spent = total_cost(done)
    cmd = "python3 evals/live.py --model %s --reps %d --out %s%s%s --yes" % (
        a.model, a.reps, out, " --pilot" if a.pilot else "", " --budget-usd <higher>" if res["stop"] == "budget" else "")
    if res["stop"] or len(done) < len(cells):
        print("\nStopped (%s) after %d of %d runs, $%.4f spent. Nothing was written to the repository." % (
            res["stop"] or "incomplete", len(done), len(cells), spent))
        print("Resume with:\n  " + cmd)
        return 2
    dest = finalize(out, a.model, state, done, a.results_dir, a.pilot)
    print("\n%d runs, $%.4f (API-equivalent). Results: %s" % (len(done), spent, dest))
    if not a.pilot and not a.no_append:
        import live_table
        live_table.update()
        print("LIVE.md rebuilt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
