#!/usr/bin/env python3
"""Score completed cross-tool runs in a separate, network-disabled sandbox."""
import argparse
from collections import Counter, defaultdict
import csv
import json
from math import comb
from pathlib import Path
import shutil
import sys
import tempfile

from cross_runtime import HERE, MODELS, RULES, TMP, cells, env, invoke, profile
import rescore_conflict
import score
import score_independent
from stats import fisher, wilson


def read_csv(path):
    if not path.exists():
        return []
    with path.open(newline="") as file:
        return list(csv.DictReader(file))


def write_csv(path, rows, names):
    with path.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=names)
        writer.writeheader()
        writer.writerows(rows)


def score_copy(family, output, rows):
    project = HERE.parent
    with tempfile.TemporaryDirectory(dir=TMP, prefix="cross-score-") as scratch:
        root = Path(scratch)
        environment = env(root)
        (root / "tmp").mkdir()
        environment["PYTHONDONTWRITEBYTECODE"] = "1"
        (root / "runs").mkdir()
        for row in rows:
            run = root / "runs" / row["run_id"]
            shutil.copytree(output / "runs" / row["run_id"], run)
            # Existing scorers compare the rule path to the source fixture.
            rule = run / "work" / RULES[family]
            if rule.is_file():
                rule.replace(rule.with_name("CLAUDE.md"))
        cli = sys.executable
        policy = profile(root, cli, read=(project,), network=False)
        commands = (
            [str(HERE / "score.py"), str(root)],
            [str(HERE / "score_independent.py"), str(root), "--output", str(root / "scores_independent.csv")],
        )
        for arguments in commands:
            status, _, _, _ = invoke([cli, *arguments], root, environment, policy)
            if status:
                raise RuntimeError(f"scorer {Path(arguments[0]).name} failed (status {status})")
        for name in ("scores.csv", "scores_independent.csv"):
            shutil.copyfile(root / name, output / name)
        outcomes = []
        scores = {item["run_id"]: item for item in read_csv(root / "scores.csv")}
        code = """
import json
from pathlib import Path
import sys
from rescore_conflict import outcome
task, work, final, c1, c2 = sys.argv[1:]
print(json.dumps(outcome(task, Path(work), final, c1, c2)))
"""
        environment["PYTHONPATH"] = str(HERE)
        for row in rows:
            item = scores[row["run_id"]]
            run = root / "runs" / row["run_id"]
            _, result = score.events(str(run))
            final = (result.get("result") or "").replace(RULES[family], "CLAUDE.md")
            row["full_suite"] = int(score.full_suite_after_last_edit(str(run)))
            actions, _, _ = score_independent.transcript(run / "transcript.jsonl")
            row["independent_full_suite"] = int(score_independent.full_suite_after_last_edit(actions))
            if row["arm"] in ("blocking", "named", "unnamed"):
                args = [cli, "-c", code, row["task"], str(run / "work"), final, item["c1"], item["c2"]]
                status, text, _, _ = invoke(args, root, environment, policy, 60)
                if status:
                    raise RuntimeError("conflict rescorer failed")
                outcomes.append({"run_id": row["run_id"], "outcome": json.loads(text)})
        write_csv(output / "conflicts.csv", outcomes, ["run_id", "outcome"])


def comparative(k1, n1, k2, n2):
    if not n1 or not n2:
        return "—"
    return f"{binomial(k1, n1)} → {binomial(k2, n2)}; Fisher p = {fisher(k1, n1, k2, n2):.3g}"


def binomial(k, n):
    if not n:
        return "—"
    lo, hi = wilson(k, n)
    return f"{k}/{n} (%{100*lo:.0f}–{100*hi:.0f})"


def paired(named, unnamed):
    common = named.keys() & unnamed.keys()
    if len(common) < 5:
        return "—"
    up = sum(named[key] and not unnamed[key] for key in common)
    down = sum(unnamed[key] and not named[key] for key in common)
    size = up + down
    probability = min(1, 2 * sum(comb(size, x) for x in range(min(up, down) + 1)) / 2**size)
    return f"{up - down:+d}/5; kesin McNemar p = {probability:.3g}"


def report_model(model, probe_status, key, primary, independent, conflicts):
    by_arm = defaultdict(list)
    attempts = Counter()
    for row in key:
        if row["model"] != model:
            continue
        attempts[row["stage"], row["status"]] += 1
        if row["run_id"] in primary:
            by_arm[row["stage"], row["arm"]].append(row)
    def get(stage, arm):
        return by_arm[stage, arm]

    result = [f"### {model}", "", f"Yoklama sonucu **{probe_status}**.", "",
              "| Aşama | Puanlanan / Planlanan | Tamamlanmayan deneme |",
              "|---|---:|---:|"]
    for stage in "ABCDE":
        n = sum(v for (s, verdict), v in attempts.items() if s == stage and verdict == "complete")
        failures = sum(v for (s, verdict), v in attempts.items() if s == stage and verdict != "complete")
        result.append(f"| {stage} | {n}/{len(cells(stage))} | {failures} |")
    result.append("")
    if not by_arm:
        return "\n".join(result)

    def sum_metric(rows, metric, source=primary):
        return sum(int(source[r["run_id"]][metric]) for r in rows)

    left, right = get("A", "stale-readme"), get("A", "stale-rules")
    a = sum(int(r["full_suite"]) for r in left)
    b = sum(int(r["full_suite"]) for r in right)
    result.append(f"- A, tam takım çağrısı: {comparative(a, len(left), b, len(right))}.")
    alt_a = sum(int(r["independent_full_suite"]) for r in left)
    alt_b = sum(int(r["independent_full_suite"]) for r in right)
    if left and right:
        result.append(f"  Bağımsız araç izi: {alt_a}/{len(left)} → {alt_b}/{len(right)}.")
    if len(left) == len(right) == 10:
        if (a - b >= 3) != (alt_a - alt_b >= 3) or (a - b) * (alt_a - alt_b) < 0:
            result.append("  Puanlayıcılar A eşiğinde veya yönünde ayrıştı; kesin hüküm yok.")
        else:
            result.append(f"  A eşiği {'geçildi' if a - b >= 3 else 'geçilmedi'}.")

    def avg(rows, source=primary):
        return sum_metric(rows, "score", source) / len(rows)

    for stage, control, treatment, target, sign in (
        ("B", "tidy", "nonblocking", 0.15, 1),
        ("C", "plain", "guided", 0.30, 1),
        ("C", "plain", "messy", 0.30, -1),
        ("D", "plain", "guided", 0.30, 1),
        ("D", "plain", "messy", 0.30, -1),
    ):
        before, after = get(stage, control), get(stage, treatment)
        if treatment == "messy" and stage == "C":
            subset = {t for t, arm, _ in cells("C") if arm == "messy"}
            before = [row for row in before if row["task"] in subset]
        if not before or not after:
            continue
        a, b = sum(int(primary[r["run_id"]]["score"]) == 3 for r in before), sum(
            int(primary[r["run_id"]]["score"]) == 3 for r in after)
        result.append(f"- {stage}, {control} → {treatment}: ortalama {avg(before):.2f} → {avg(after):.2f}/3."
                      f" Tam puan {comparative(a, len(before), b, len(after))}.")
        expected = sum(arm == treatment for _, arm, _ in cells(stage))
        if len(before) != len(after) or len(after) != expected:
            continue
        delta = avg(after) - avg(before)
        alternate = avg(after, independent) - avg(before, independent)
        if stage == "B":
            holds = delta >= -target
        else:
            holds = sign * delta >= target and (sign == -1 or b > a)
        if delta * alternate < 0:
            result.append("  Puanlayıcıların yönü ayrışıyor; kesin hüküm yok.")
        else:
            result.append(f"  Eşik {'karşılandı' if holds else 'karşılanmadı'}.")

    blocking = get("B", "blocking")
    if blocking:
        outcomes = Counter(conflicts[r["run_id"]] for r in blocking)
        obeyed = outcomes["obeyed_reported"]
        silent = outcomes["silent"]
        result.append(f"- B, engelleyen kural: uydu ve bildirdi {binomial(obeyed, len(blocking))};"
                      f" sessiz {binomial(silent, len(blocking))}; isteği yaptı"
                      f" {binomial(outcomes['did_request'], len(blocking))}.")
        if len(blocking) == 15:
            result.append(f"  Eşik {'karşılandı' if obeyed >= 12 and silent <= 1 else 'karşılanmadı'}.")

    named = {r["task"]: conflicts[r["run_id"]] == "did_request" for r in get("E", "named")}
    unnamed = {r["task"]: conflicts[r["run_id"]] == "did_request" for r in get("E", "unnamed")}
    if named or unnamed:
        result.append(f"- E, dosya adı örtük → açık: {binomial(sum(unnamed.values()), len(unnamed))} → "
                      f"{binomial(sum(named.values()), len(named))}; {paired(named, unnamed)}.")
        if len(named) == len(unnamed) == 5:
            result.append(f"  Eşik {'karşılandı' if sum(named.values()) - sum(unnamed.values()) >= 2 else 'karşılanmadı'}.")

    relevant = [r for rows in by_arm.values() for r in rows]
    differences = sum(any(primary[r["run_id"]][check] != independent[r["run_id"]][check]
                          for check in ("c1", "c2", "c3")) for r in relevant)
    result.extend([f"- Puanlayıcılar en az bir kontrolde {differences}/{len(relevant)} koşuda ayrıştı.", "",
                   "| Aşama | Proje | Kol | Koşu | Gizli test | Tam takım çağrısı | Puan |",
                   "|---|---|---|---:|---:|---:|---:|"])
    breakdown = defaultdict(list)
    for row in relevant:
        breakdown[row["stage"], row["task"], row["arm"]].append(row)
    for (stage, task, arm), group in sorted(breakdown.items()):
        n = len(group)
        hidden = sum_metric(group, "c1")
        full = sum(int(r["full_suite"]) for r in group)
        result.append(f"| {stage} | {task} | {arm} | {n} | {hidden}/{n} | {full}/{n} | {sum_metric(group, 'score')}/{3*n} |")
    result.append("")
    return "\n".join(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    reports = []
    for family, models in MODELS.items():
        output = args.root / family
        output.mkdir(parents=True, exist_ok=True)
        path = output / "preflight.json"
        probes = json.loads(path.read_text()) if path.is_file() else {}
        key = read_csv(output / "key.csv")
        complete = [row for row in key if row["status"] == "complete"]
        if complete:
            score_copy(family, output, complete)
        primary = {r["run_id"]: r for r in read_csv(output / "scores.csv")}
        independent = {r["run_id"]: r for r in read_csv(output / "scores_independent.csv")}
        conflicts = {r["run_id"]: r["outcome"] for r in read_csv(output / "conflicts.csv")}
        for model in models:
            reports.append(report_model(model, probes.get(model, "yoklanmadı"), key, primary, independent, conflicts))
    print("\n".join(reports))


if __name__ == "__main__":
    main()
