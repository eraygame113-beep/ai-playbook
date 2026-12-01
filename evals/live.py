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
import subprocess, sys, tarfile, threading, unicodedata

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
    """Cost and health of one run from its transcript. infra_reason names why a run must not be scored:
    no_result (the CLI died or timed out before the result event), api_error, limit_or_auth."""
    res, version = None, None
    bad = {"has_result": False, "cost": None, "infra": True, "infra_reason": "no_result", "model_ids": [], "version": None}
    if not os.path.exists(path):
        return bad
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
        return dict(bad, version=version)
    text = str(res.get("result") or "")
    reason = None
    if res.get("api_error_status") not in (None, 0):
        reason = "api_error"
    elif res.get("is_error") and INFRA_RE.search(text):
        reason = "limit_or_auth"
    return {"has_result": True, "cost": res.get("total_cost_usd"), "infra": reason is not None, "infra_reason": reason,
            "model_ids": sorted((res.get("modelUsage") or {}).keys()), "version": version}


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
    """(mean cost per run, mean seconds per run, n, scope, model ids) from earlier runs of this model, or None.
    Prefers runs of the pack's own tasks and arms. Other models are never used. An alias such as "opus"
    matches earlier runs made under that alias, which may have been a different version: the ids are returned."""
    mine = [h for h in hist if model in (h["alias"], h["model_id"])]
    pack = [h for h in mine if h["task"] in tasks and h["arm"] in arms]
    for scope, rows in (("pack cells", pack), ("other runs of this model", mine)):
        if rows:
            w = [h.get("weight", 1) for h in rows]
            cost = sum(h["cost"] * x for h, x in zip(rows, w)) / sum(w)
            secs = [(h["seconds"], x) for h, x in zip(rows, w) if h["seconds"] is not None]
            sec = sum(s * x for s, x in secs) / sum(x for _, x in secs) if secs else None
            return cost, sec, sum(w), scope, sorted({h["model_id"] for h in rows if h["model_id"]})
    return None


def over_budget(spent, guess, budget):
    return budget is not None and spent + guess > budget


# ---------------------------------------------------------------- personal data

def fold(s):
    """ASCII form of a name (c-cedilla to c, and so on)."""
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def full_names():
    names = []
    for cmd in (["git", "config", "--global", "user.name"], ["id", "-F"]):
        try:
            n = subprocess.run(cmd, capture_output=True, text=True, timeout=10).stdout.strip()
        except (OSError, subprocess.SubprocessError):
            n = ""
        if n and n not in names:
            names.append(n)
    return names


def personal_markers():
    home = os.path.expanduser("~")
    user = getpass.getuser()
    host = socket.gethostname().split(".")[0]
    fulls = full_names()
    parts = set()
    for n in fulls:
        for p in n.split():
            if len(p) >= 3:
                parts.update({p, fold(p)})
    # a surname that only exists inside the account name (erayyartunc = eray + yartunc)
    for p in list(parts):
        pl = fold(p).lower()
        if user.lower().startswith(pl) and len(user) - len(pl) >= 3:
            parts.add(user[len(pl):])
    return {"home": home, "user": user if len(user) >= 3 else "", "host": host if len(host) >= 4 else "",
            "names": sorted(parts), "full_names": sorted({x for n in fulls for x in (n, fold(n))})}


EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")
SAFE_EMAILS = {"noreply@anthropic.com"}
ABS_HOME_RE = re.compile(r"/(Users|home)/(?!user\b)[^/\s\"'\\]+")
VOLUMES_RE = re.compile(r"/Volumes/(?!volume\b)[^/\s\"'\\]+")
IP_RE = re.compile(r"(?<![\w.])(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)(?![\w.])"
                   r"|(?<![\w:])(?:[0-9A-Fa-f]{1,4}:){7}[0-9A-Fa-f]{1,4}(?![\w:])"
                   r"|(?<![\w:])(?:[0-9A-Fa-f]{1,4}:){1,6}:(?:[0-9A-Fa-f]{1,4})?(?![\w:])")
SECRET_RES = [re.compile(p) for p in (
    r"sk-ant-[A-Za-z0-9_-]{6,}", r"\bsk-[A-Za-z0-9]{20,}", r"\bgh[pousr]_[A-Za-z0-9]{16,}",
    r"\bgithub_pat_[A-Za-z0-9_]{16,}", r"\bAKIA[0-9A-Z]{16}\b", r"\bxox[abprs]-[A-Za-z0-9-]{10,}",
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----", r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}")]
TOKEN_RE = re.compile(r"(?<![A-Za-z0-9_+=-])[A-Za-z0-9_+=-]{40,}(?![A-Za-z0-9_+=-])")
UUID_RE = re.compile(r"[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}")


def _is_token(tok):
    """A long mixed letter and digit string that is not a hash or a UUID (those are not secrets, and the
    pack hash must stay readable)."""
    return (any(c.isdigit() for c in tok) and any(c.isalpha() for c in tok)
            and not re.fullmatch(r"[0-9a-fA-F]+", tok) and not UUID_RE.fullmatch(tok))


def _word(p):
    return re.compile(r"(?<!\w)" + re.escape(p) + r"(?!\w)", re.I)


def sanitize_text(s, markers=None, out_dir=None):
    m = markers or personal_markers()
    if out_dir:
        s = s.replace(out_dir.rstrip("/"), "<out>")
    if m.get("home") and m["home"] not in ("/", ""):
        s = s.replace(m["home"], "<home>")
    s = ABS_HOME_RE.sub(lambda g: "/%s/user" % g.group(1), s)
    s = VOLUMES_RE.sub("/Volumes/volume", s)
    for r in SECRET_RES:
        s = r.sub("<secret>", s)
    s = IP_RE.sub("<ip>", s)
    for k in ("user", "host"):
        if m.get(k):
            s = re.sub(re.escape(m[k]), "user" if k == "user" else "host", s, flags=re.I)
    for n in sorted(m.get("full_names", []), key=len, reverse=True):
        s = _word(n).sub("<name>", s)
    for n in sorted(m.get("names", []), key=len, reverse=True):
        s = _word(n).sub("<name>", s)
    s = EMAIL_RE.sub(lambda g: g.group(0) if g.group(0) in SAFE_EMAILS else "<email>", s)
    return TOKEN_RE.sub(lambda g: "<token>" if _is_token(g.group(0)) else g.group(0), s)


def leaks(s, markers=None):
    """What a published copy must not contain. Empty list = clean. Same patterns as sanitize_text."""
    m = markers or personal_markers()
    found = []
    if m.get("home") and m["home"] not in ("/", "") and m["home"] in s:
        found.append("home folder path")
    for k in ("user", "host"):
        if m.get(k) and re.search(re.escape(m[k]), s, re.I):
            found.append("%s name" % k)
    if any(_word(n).search(s) for n in m.get("names", []) + m.get("full_names", [])):
        found.append("personal name")
    if ABS_HOME_RE.search(s):
        found.append("absolute user path")
    if VOLUMES_RE.search(s):
        found.append("volume name")
    if any(r.search(s) for r in SECRET_RES):
        found.append("secret or key")
    if IP_RE.search(s):
        found.append("ip address")
    if any(e not in SAFE_EMAILS for e in EMAIL_RE.findall(s)):
        found.append("email address")
    if any(_is_token(x) for x in TOKEN_RE.findall(s)):
        found.append("long token")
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


def failed_path(out):
    return os.path.join(out, "failed.jsonl")


def read_jsonl(p):
    """Rows of a jsonl file. A last line cut off by a kill is dropped (and the file rewritten without it);
    a broken line anywhere else is an error."""
    if not os.path.exists(p):
        return []
    lines = [l for l in open(p).read().split("\n") if l.strip()]
    rows = []
    for i, line in enumerate(lines):
        try:
            rows.append(json.loads(line))
        except ValueError:
            if i != len(lines) - 1:
                raise ValueError("%s: line %d is not valid JSON" % (p, i + 1))
            with open(p, "w") as f:
                f.write("".join(l + "\n" for l in lines[:i]))
    return rows


def load_done(out):
    return read_jsonl(done_path(out))


def load_failed(out):
    return read_jsonl(failed_path(out))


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


def classify_failure(res, info):
    """Why an attempt must not be scored, or None. timeout: the run hit run.py's time limit."""
    if res.get("status") == "timeout":
        return "timeout"
    if res.get("run_id") is None:
        return "not_started"
    return info["infra_reason"]


def append_jsonl(p, row):
    with open(p, "a") as f:
        f.write(json.dumps(row) + "\n")


def execute(out, model, todo, runner=real_runner, budget=None, hist_cost=None, workers=1,
            max_attempts=MAX_ATTEMPTS, log=lambda *a: print(*a, flush=True), hash_fn=None, start_hash=None):
    """Run the cells in order; append each accepted run to done.jsonl and each failed attempt to failed.jsonl.
    Returns {'stop': reason or None, 'infra': failed attempts}.
    Rerun rule (LIVE-PREREG.md, Amendment 1): an attempt that produced no result event (CLI died, rate limit,
    login, API error, time limit) is deleted and rerun, at most max_attempts attempts per cell. The last attempt
    of a cell that timed out is kept and scored as it is (a slow run is a result); any other cell that fails
    max_attempts times stops the run. Every retry and its reason is written to the run's row.
    Budget: checked before each run against spent (accepted runs and failed attempts) plus the expected cost
    of the next one; with workers > 1 it can overshoot by up to workers - 1 runs.
    Pack: if hash_fn() differs from start_hash before or after a run, the run stops."""
    lock = threading.Lock()
    done, failed = load_done(out), load_failed(out)
    state = {"stop": None, "infra": 0, "n": len(done)}
    total = len(todo) + len(done)

    def spent():
        return total_cost(done) + total_cost(failed)

    def one(cell):
        task, arm, rep = cell
        reasons = []
        for attempt in range(1, max_attempts + 1):
            with lock:
                if state["stop"]:
                    return
                if hash_fn and hash_fn() != start_hash:
                    state["stop"] = "the frozen pack changed while the run was going (task folders, score.py, run.py or guided-rules.md)"
                    return
                costs = [d["cost"] for d in done if d.get("cost") is not None]
                guess = sum(costs) / len(costs) if costs else (hist_cost or 0.0)
                if over_budget(spent(), guess, budget):
                    state["stop"] = "budget"
                    return
            res = runner(task, arm, model, out)
            rid = res.get("run_id")
            info = (summarize_transcript(os.path.join(out, "runs", rid, "transcript.jsonl")) if rid
                    else {"infra_reason": "not_started", "cost": None, "model_ids": [], "version": None})
            reason = classify_failure(res, info)
            timeout_kept = reason == "timeout" and attempt == max_attempts and rid
            if reason and not timeout_kept:
                with lock:
                    state["infra"] += 1
                    row = {"task": task, "arm": arm, "rep": rep, "run_id": rid, "attempt": attempt, "reason": reason,
                           "cost": info["cost"]}
                    failed.append(row)
                    append_jsonl(failed_path(out), row)
                if rid:
                    shutil.rmtree(os.path.join(out, "runs", rid), ignore_errors=True)
                reasons.append(reason)
                log("  run failed (%s, not scored): %s %s attempt %d/%d %s" % (reason, task, arm, attempt, max_attempts, res.get("error", "")))
                continue
            try:
                secs = json.load(open(os.path.join(out, "runs", rid, "meta.json"))).get("seconds")
            except (OSError, ValueError):
                secs = None
            row = {"task": task, "arm": arm, "rep": rep, "run_id": rid, "status": res.get("status"),
                   "cost": info["cost"], "seconds": secs, "model_ids": info["model_ids"], "version": info["version"],
                   "attempts": attempt, "retries": reasons, "timeout_kept": bool(timeout_kept),
                   "pack_hash": hash_fn() if hash_fn else None}
            with lock:
                done.append(row)
                append_jsonl(done_path(out), row)
                state["n"] += 1
                log("[%d/%d] %s %s rep %d: status %s, $%.4f (spent $%.4f)"
                    % (state["n"], total, task, arm, rep, res.get("status"), info["cost"] or 0, spent()))
                if hash_fn and row["pack_hash"] != start_hash:
                    state["stop"] = "the frozen pack changed during a run"
            return
        with lock:
            state["stop"] = "run failed %d times in a row (%s %s: %s); check login, limits, network" % (
                max_attempts, task, arm, ", ".join(reasons))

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


def claim_result_dir(results_root, date, model, pilot):
    """Create and return (folder, run number). Never reuses a folder: a second run of the same model on the
    same day gets -2, -3, ..."""
    base = os.path.join(results_root, ("pilot-" if pilot else "") + "%s-%s" % (date, slug(model)))
    os.makedirs(results_root, exist_ok=True)
    n = 1
    while True:
        path = base if n == 1 else "%s-%d" % (base, n)
        try:
            os.mkdir(path)
            return path, n
        except FileExistsError:
            n += 1


def claude_version():
    try:
        return subprocess.run(["claude", "--version"], capture_output=True, text=True, timeout=30).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def build_meta(state, model, done, failed, scores, key, pilot, tar_status, folder, run_number):
    """The numbers of one result folder. Pure: tested without a model or the scorer."""
    expected = set(cell_order(state["reps"]))
    got = [(d["task"], d["arm"], d["rep"]) for d in done]
    cost = total_cost(done)
    cost_failed = total_cost(failed)
    pts = sum(int(r["score"]) for r in scores)
    secs = [d["seconds"] for d in done if d.get("seconds") is not None]
    hashes = sorted({d.get("pack_hash") or "unknown" for d in done})
    reasons = {}
    for d in done:
        for r in d.get("retries", []):
            reasons[r] = reasons.get(r, 0) + 1
    return {"pack": PACK, "pack_hash": state["pack_hash"], "pack_hashes_of_runs": hashes,
            "pack_matches": hashes == [PACK_HASH] and state["pack_hash"] == PACK_HASH,
            "pack_mixed": len(hashes) > 1,
            "model": model, "model_ids": sorted({i for d in done for i in d.get("model_ids", [])}),
            "claude_version": state["claude_version"],
            "claude_versions_seen_in_runs": sorted({d["version"] for d in done if d.get("version")}),
            "date": state["date"], "pilot": pilot, "folder": os.path.basename(folder), "run_number": run_number,
            "reps": state["reps"], "seed": state["seed"], "order_sha256": state["order_sha256"],
            "runs": len(done), "runs_expected": len(expected),
            "complete": len(got) == len(set(got)) and set(got) == expected,
            "retries_total": sum(d.get("attempts", 1) - 1 for d in done), "retries_by_reason": reasons,
            "cells_with_retries": sum(1 for d in done if d.get("attempts", 1) > 1),
            "failed_attempts": len(failed), "timeouts_kept_and_scored": sum(1 for d in done if d.get("timeout_kept")),
            "cost_total_usd": round(cost, 6), "cost_failed_attempts_usd": round(cost_failed, 6),
            "cost_mean_per_run_usd": round(cost / len(done), 6),
            "score_points": pts, "score_points_max": 3 * len(scores),
            "cost_per_point_usd": round(cost / pts, 6) if pts else None,
            "seconds_total": sum(secs), "seconds_mean_per_run": round(sum(secs) / len(secs), 1) if secs else None,
            "cost_basis": "total_cost_usd reported by Claude Code (API-equivalent list price, not a bill)",
            "arms": arm_stats(scores, key), "transcripts": tar_status}


def finalize(out, model, state, done, results_root, pilot=False, log=print):
    """Score the accepted runs, write a NEW result folder (never an existing one). Returns its path."""
    py = sys.executable
    subprocess.run([py, os.path.join(HERE, "score.py"), out], check=True, stdout=subprocess.DEVNULL)
    table = subprocess.run([py, os.path.join(HERE, "report.py"), out], capture_output=True, text=True, check=True).stdout
    scores = list(csv.DictReader(open(os.path.join(out, "scores.csv"))))
    key = list(csv.DictReader(open(os.path.join(out, "key.csv"))))
    tar_bytes, problems = build_tarball(out, [d["run_id"] for d in done])
    dest, number = claim_result_dir(results_root, state["date"], model, pilot)
    if problems:
        log("WARNING: transcripts still hold personal data after cleaning; NOT writing transcripts.tar.gz:\n  "
            + "\n  ".join(problems[:10]))
        tar_status = "withheld: personal data could not be removed"
    else:
        open(os.path.join(dest, "transcripts.tar.gz"), "wb").write(tar_bytes)
        tar_status = "sanitized"
    for n in ("scores.csv", "key.csv"):
        shutil.copy(os.path.join(out, n), os.path.join(dest, n))
    open(os.path.join(dest, "table.md"), "w").write(table)
    meta = build_meta(state, model, done, load_failed(out), scores, key, pilot, tar_status, dest, number)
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


def fmt_estimate(est, n_runs, workers, model=""):
    if not est:
        return "unknown (no earlier run of this model carries total_cost_usd; other models are not used)", "unknown"
    cost, secs, n, scope, ids = est
    c = "$%.2f for %d runs (mean $%.4f per run, from %d earlier runs: %s; API-equivalent list price)" % (
        cost * n_runs, n_runs, cost, n, scope)
    if model and model not in ids:
        c += ("\n  note: %r is an alias; the earlier runs used %s, and the alias may point to a different "
              "version now, so this is a rough guide" % (model, ", ".join(ids) or "unknown ids"))
    t = "unknown" if secs is None else "about %.0f min (mean %.0f s per run, %d at a time)" % (
        secs * n_runs / max(workers, 1) / 60, secs, workers)
    return c, t


def validate_resume(state, model, reps, pilot, h, out):
    """Exit unless a work folder may be resumed with these arguments and this pack."""
    if state.get("filed_to"):
        sys.exit("this work folder was already filed in %s. Results are never overwritten: for another run "
                 "of the same model start a fresh folder with --out <new folder> (it gets its own result "
                 "folder, -2, -3, ... on the same day)." % state["filed_to"])
    if state["reps"] != reps or state["model"] != model:
        sys.exit("%s was started with model %s and --reps %d; use the same values to resume" % (out, state["model"], state["reps"]))
    if bool(state.get("pilot")) != bool(pilot):
        sys.exit("%s was started %s --pilot; resume it the same way (a pilot never becomes an official run)" % (
            out, "with" if state.get("pilot") else "without"))
    if state["pack_hash"] != h:
        sys.exit("the frozen pack changed since this folder was started (hash %s, was %s). Rows would mix packs; "
                 "start a fresh folder with --out, or restore the pack." % (h[:12], state["pack_hash"][:12]))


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
    cost_txt, time_txt = fmt_estimate(est, len(todo), a.workers, a.model)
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
        validate_resume(state, a.model, a.reps, a.pilot, h, out)
    else:
        state = {"pack": PACK, "model": a.model, "reps": a.reps, "seed": SEED, "date": datetime.date.today().isoformat(),
                 "claude_version": claude_version(), "pack_hash": h, "order_sha256": order_digest(cells), "pilot": a.pilot}
    json.dump(state, open(sp, "w"), indent=1)
    gone = clean_orphans(out, done)
    if gone:
        print("removed %d unfinished run folders left by an earlier stop" % len(gone))
    res = execute(out, a.model, todo, budget=a.budget_usd, hist_cost=est[0] if est else None, workers=a.workers,
                  hash_fn=pack_hash, start_hash=state["pack_hash"])
    done = load_done(out)
    write_key(out, a.model, done)
    spent = total_cost(done) + total_cost(load_failed(out))
    cmd = "python3 evals/live.py --model %s --reps %d --out %s%s%s --yes" % (
        a.model, a.reps, out, " --pilot" if a.pilot else "", " --budget-usd <higher>" if res["stop"] == "budget" else "")
    if res["stop"] or len(done) < len(cells):
        print("\nStopped (%s) after %d of %d runs, $%.4f spent. Nothing was written to the repository." % (
            res["stop"] or "incomplete", len(done), len(cells), spent))
        print("Resume with:\n  " + cmd)
        return 2
    dest = finalize(out, a.model, state, done, a.results_dir, a.pilot)
    state["filed_to"] = os.path.relpath(dest, os.path.dirname(HERE)) if dest.startswith(HERE) else dest
    json.dump(state, open(sp, "w"), indent=1)
    print("\n%d runs, $%.4f (API-equivalent). Results: %s" % (len(done), spent, dest))
    if not a.pilot and not a.no_append:
        import live_table
        live_table.update()
        print("LIVE.md rebuilt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
