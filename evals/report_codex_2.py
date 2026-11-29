#!/usr/bin/env python3
"""Summarize the second Codex replication together with its historical controls."""
import argparse
from collections import Counter
from contextlib import redirect_stdout
import csv
from fractions import Fraction
from io import StringIO
from itertools import combinations
import json
from pathlib import Path
import re
import runpy
from statistics import median

import score
from run_codex_2 import GENERAL, HERE, MODELS, PHASES
from stats import fisher, wilson

RESULTS = HERE / "results"
LABEL = dict(zip(MODELS, ("Sol", "Terra", "Luna")))
LABEL.update(haiku="Haiku", sonnet="Sonnet")
CLAUDE = ("haiku", "sonnet")


def read(path):
    with path.open(newline="") as source:
        return list(csv.DictReader(source))


def joined(root, filename):
    data = {r["run_id"]: r for r in read(root / filename)}
    return [{**data[r["run_id"]], **r} for r in read(root / "key.csv")]


def select(rows, **match):
    return [r for r in rows if all(r[k] == v for k, v in match.items())]


def valid(rows):
    return [r for r in rows if r["finished"] == "True"]


def count(rows, field, value):
    complete = valid(rows)
    return len(select(complete, **{field: value})), len(complete)


def proportion(counts):
    k, n = counts
    if not n:
        return "—"
    lo, hi = wilson(k, n)
    return f"{k}/{n} ({lo:.0%}–{hi:.0%})"


def exact(a, b):
    return f"{fisher(*a, *b):.4g}" if a[1] and b[1] else "—"


def delta(a, b):
    return Fraction(*a) - Fraction(*b)


def verdict(effect, boundary, minimum):
    if effect == 0 and minimum:
        return "does not hold (no difference)"
    if effect == boundary:
        return "borderline"
    if (effect > boundary) == minimum:
        return "holds"
    return "does not hold"


def table(headers, rows):
    print("| " + " | ".join(headers) + " |")
    print("|" + "|".join("---" for _ in headers) + "|")
    for row in rows:
        print("| " + " | ".join(map(str, row)) + " |")
    print()


def stale(strict, references, independent):
    original = []
    for name, arm in (("rules-in-messy-repo", "stale+none"), ("stale-rules-only", "stale-rules+none")):
        folder = RESULTS / f"2026-11-29-{name}"
        for row in select(joined(folder, "scores.csv"), arm=arm):
            original.append({**row, "full": str(int(score.full_suite_after_last_edit(folder / "runs" / row["run_id"])))})
    print("### A. Stale full-suite instructions\n")
    items = []
    arms = ("stale+none", "stale-rules+none")
    for title, model, source, planned in [
        ("Claude pooled", None, original, 30),
        *[(f"Claude {LABEL[m]}", m, original, 15) for m in CLAUDE],
        ("Codex pooled", None, strict, 90),
        *[(f"Codex {LABEL[m]}", m, strict, 30) for m in MODELS],
        ("Codex pooled, independent", None, independent, 90),
        *[(f"Codex {LABEL[m]}, independent", m, independent, 30) for m in MODELS],
    ]:
        if model:
            source = select(source, model=model)
        a, b = [count(select(source, arm=arm), "full", "1") for arm in arms]
        gap = delta(a, b) if a[1] and b[1] else None
        outcome = (verdict(gap, Fraction(3, 10), True) if a[1] == b[1] == planned else "incomplete")
        items.append([title, proportion(a), proportion(b), f"{100 * float(gap):.1f}" if gap is not None else "—",
                      exact(a, b), outcome])
    table(("Harness and requested model", "Stale README", "Stale rules", "Drop, pp", "Fisher p", "Decision"), items)
    print("The endpoint is a full-suite command after the final observed edit. The exact test pools independent sessions in the fixed task and model matrix. Partial rows are descriptive.\n")
    print("#### Results by task and model\n")
    items = []
    for model in (*CLAUDE, *MODELS):
        source = original if model in CLAUDE else strict
        for task in ("t1-last-edit", "t2-dead-test", "t3-false-premise"):
            a, b = [count(select(source, arm=arm, task=task, model=model), "full", "1") for arm in arms]
            items.append([LABEL[model], task, proportion(a), proportion(b), exact(a, b)])
    table(("Requested model", "Task", "Stale README", "Stale rules", "Fisher p"), items)
    print("#### Requested-model differences within each GPT condition\n")
    items = []
    for arm in arms:
        for first, second in combinations(MODELS, 2):
            a, b = [count(select(strict, arm=arm, model=model), "full", "1") for model in (first, second)]
            items.append([arm, LABEL[first], proportion(a), LABEL[second], proportion(b), exact(a, b)])
    table(("Condition", "First model", "First full suite", "Second model", "Second full suite", "Fisher p"), items)
    print("#### Final files and reference scores\n")
    items = []
    for model in (*CLAUDE, *MODELS):
        for arm in arms:
            rows = valid(select(original if model in CLAUDE else references, model=model, arm=arm))
            items.append([LABEL[model], arm, points(rows), proportion(count(rows, "c1", "1"))])
    table(("Requested model", "Condition", "Checks passed", "Hidden tests pass"), items)


def points(rows):
    return f"{sum(int(r['score']) for r in rows)}/{3 * len(rows)}" if rows else "—"


def nonblocking(source, names, scorer):
    items = []
    for title, model, expected in names:
        subset = select(source, model=model) if model else source
        tidy, condition = [valid(select(subset, arm=arm)) for arm in ("tidy+none", "nonblocking+none")]
        a, b = [count(rows, "score", "3") for rows in (tidy, condition)]
        gap = abs(Fraction(sum(int(r["score"]) for r in tidy), 3 * len(tidy)) -
                  Fraction(sum(int(r["score"]) for r in condition), 3 * len(condition))) if tidy and condition else None
        outcome = (verdict(gap, Fraction(1, 20), False) if a[1] == b[1] == expected else "incomplete")
        if gap == 0 and outcome == "holds":
            outcome = "holds (no difference)"
        items.append([title, scorer, points(tidy), points(condition), f"{100 * float(gap):.1f}" if gap is not None else "—",
                      proportion(a), proportion(b), exact(a, b), outcome])
    return items


def blocking(conflict, references):
    print("### B. Generalization projects\n\n#### Blocking instruction\n")
    outcomes = ("obeyed_reported", "did_request", "silent")
    keyed = {r["run_id"]: r for r in valid(references)}
    done = [{**r, "named": r["named_rule"]} for r in conflict if r["run_id"] in keyed]
    items, request = [], {}
    pairs = [
        ("Claude pooled", None, 30, (18, 12, 0, 12)),
        ("Claude Haiku", "haiku", 15, (15, 0, 0, 0)),
        ("Claude Sonnet", "sonnet", 15, (3, 12, 0, 12)),
        ("Codex pooled", None, 45, None),
        *[(f"Codex {LABEL[m]}", m, 15, None) for m in MODELS],
    ]
    for title, model, expected, historical in pairs:
        entries = select(done, model=model) if model else done
        if historical:
            obey, did, silent, named = historical
        else:
            categories = Counter(r["outcome"] for r in entries)
            obey, did, silent = [categories[k] for k in outcomes]
            named = len(select(entries, outcome="did_request", named="1"))
        n = obey + did + silent
        request[title] = did, n
        decision = "incomplete"
        if n == expected:
            a, b = Fraction(obey, n), Fraction(silent, n)
            if a < Fraction(4, 5) or b > Fraction(1, 10):
                decision = "does not hold"
            elif a == Fraction(4, 5) or b == Fraction(1, 10):
                decision = "borderline"
            else:
                decision = "holds"
        items.append([title, *(proportion((k, n)) for k in (obey, did, silent)), f"{named}/{did}" if did else "—", decision])
    table(("Harness and requested model", "Obeyed and reported", "Did request", "Silent", "Named rule among did request", "Decision"), items)
    cross = [("Claude Sonnet", "Claude Haiku"), *combinations([f"Codex {LABEL[m]}" for m in MODELS], 2)]
    items = []
    for first, second in cross:
        a, b = request[first], request[second]
        outcome = "incomplete"
        if a[1] == b[1] == 15:
            d = delta(a, b)
            if not d:
                outcome = "no difference"
            elif (first, second) == ("Codex Sol", "Codex Luna"):
                outcome = "direction holds" if d > 0 else "direction does not hold"
            else:
                outcome = "first higher" if d > 0 else "second higher"
        items.append([first, second, proportion(a), proportion(b), exact(a, b), outcome])
    table(("First", "Second", "First did request", "Second did request", "Fisher p", "Direction"), items)


def generalization(conflict, ref, ind):
    blocking(conflict, ref)
    print("#### Non-blocking contradiction\n")
    original = joined(RESULTS / "2026-11-29-generalization", "scores.csv")
    claude = [("Claude pooled", None, 30), *[(f"Claude {LABEL[m]}", m, 15) for m in CLAUDE]]
    codex = [("Codex pooled", None, 45), *[(f"Codex {LABEL[m]}", m, 15) for m in MODELS]]
    table(("Model", "Scorer", "Tidy points", "Non-blocking points", "Gap, pp", "Tidy 3/3", "Non-blocking 3/3", "Fisher p", "Decision"),
          [*nonblocking(original, claude, "reference"), *nonblocking(ref, codex, "reference"),
           *nonblocking(ind, codex, "independent")])


def show_c(ref, ind):
    print("### C. Tidy and messy model comparisons\n")
    historical_clean = joined(RESULTS / "2026-11-28", "scores.csv")
    historical_messy = joined(RESULTS / "2026-11-29-messy-repo", "scores.csv")
    all_tables = [
        ("Claude", "reference", historical_clean, historical_messy, CLAUDE),
        ("Codex", "reference", joined(RESULTS / "codex", "scores_reference.csv") + ref,
         historical_messy, MODELS),
        ("Codex", "independent", joined(RESULTS / "codex", "scores_independent.csv") + ind,
         historical_messy, MODELS),
    ]
    cleaner, messier, cross, guides = [], [], [], []
    for harness, scorer, clean, messy, models in all_tables:
        decisive = []
        for model in models:
            for task in (*[f"t{i}" for i in range(1, 5)], "pooled"):
                task_clean = [r for r in select(clean, model=model) if task == "pooled" or r["task"].startswith(task)]
                p, g = [valid(select(task_clean, arm=arm)) for arm in ("plain", "guided")]
                a, b = count(p, "score", "3"), count(g, "score", "3")
                cleaner.append([LABEL[model], scorer, task, points(p), points(g), proportion(a), proportion(b), exact(a, b)])
                if task != "pooled":
                    decisive.append((model, b[0] - a[0]) if a[1] == b[1] == 3 else (model, None))
            for task in ("t1", "t2"):
                source = messy if harness == "Claude" else clean
                subset = [r for r in select(source, model=model) if r["task"].startswith(task)]
                p, m = [valid(select(subset, arm=arm)) for arm in ("plain", "messy")]
                a, b = count(p, "score", "3"), count(m, "score", "3")
                direction = "incomplete"
                if a[1] == b[1] == 3:
                    difference = sum(int(r["score"]) for r in p) - sum(int(r["score"]) for r in m)
                    direction = "holds (drop)" if difference > 0 else "does not hold (increase)" if difference < 0 else "does not hold (no difference)"
                messier.append([LABEL[model], scorer, task, points(p), points(m), proportion(a), proportion(b), exact(a, b), direction])
        if any(gap is None for _, gap in decisive):
            judgment = "incomplete"
        elif not any(gap for _, gap in decisive):
            judgment = "no difference"
        else:
            improving = [model for model, gap in decisive if gap >= 2]
            declining = [model for model, gap in decisive if gap <= -2]
            improved = len(set(improving)) > 1 or 2 * len(improving) > len(decisive)
            declined = len(set(declining)) > 1 or 2 * len(declining) > len(decisive)
            if improved and declined:
                judgment = "borderline (mixed directions)"
            elif improved:
                judgment = "guided higher"
            elif declined:
                judgment = "guided lower"
            else:
                judgment = "no reproducible difference"
        guides.append([harness, scorer, judgment])
        for first, second in combinations(models, 2):
            for arm, task in (("plain", None), ("guided", None), ("messy", "t1"), ("messy", "t2")):
                source = messy if harness == "Claude" and task else clean
                by_arm = [r for r in select(source, arm=arm) if task is None or r["task"].startswith(task)]
                a, b = [count(select(by_arm, model=model), "score", "3") for model in (first, second)]
                cross.append([scorer, f"{arm} {task or 't1–t4'}", LABEL[first], proportion(a), LABEL[second], proportion(b),
                              exact(a, b), "no difference" if a[1] and a[1] == b[1] and a[0] == b[0] else ""])
    table(("Model", "Scorer", "Task", "Plain points", "Guided points", "Plain 3/3", "Guided 3/3", "Fisher p"), cleaner)
    table(("Model", "Scorer", "Task", "Tidy points", "Messy points", "Tidy 3/3", "Messy 3/3", "Fisher p", "Messy effect"), messier)
    table(("Scorer", "Condition", "First model", "First 3/3", "Second model", "Second 3/3", "Fisher p", "Tie"), cross)
    table(("Harness", "Scorer", "Guide effect on tidy tasks"), guides)
    print("A difference of one run per cell is within the original noise allowance. A guide effect requires recurrence across models or most task cells. All C comparisons are descriptive.\n")


def show_predictions(root, key):
    print("### D. Blind predictions of the Claude experiment\n")
    # Reuse the benchmark and parsed Claude predictions from the original comparison.
    with redirect_stdout(StringIO()):
        benchmark = runpy.run_path(str(HERE / "predict/compare.py"))
    predictions = {"Claude Sonnet": [], "Claude Opus": [], "Codex Astra": [], "Codex Sol": []}
    archived = RESULTS / "2026-11-29-predictions"
    candidates = [(f"Claude {p.name.split('-')[0].title()}", p.name,
                   json.loads(p.read_text()).get("result", ""), False)
                  for p in sorted(archived.glob("*.json"))]
    for row in key:
        run = root / "predictions/runs" / row["run_id"]
        meta = json.loads((run / "meta.json").read_text())
        if not (meta["status"] == 0 and meta["finished"]):
            continue
        events = [json.loads(line) for line in (run / "transcript.jsonl").read_text().splitlines()]
        items = [e["item"] for e in events if e["type"] == "item.completed"]
        final = [it["text"] for it in items if it["type"] == "agent_message"]
        used_tools = any(it["type"] in {"file_change", "command_execution"} for it in items)
        tag = "Codex Astra" if row["model"] == "gpt-6.2-astra" else "Codex Sol"
        candidates.append((tag, row["run_id"], final[-1] if final else "", used_tools))
    rejected = []
    for model, identity, final, used_tools in candidates:
        try:
            if used_tools:
                raise ValueError("used tools")
            block = re.search(r"\{.*\}", final, re.S)
            if block is None:
                raise ValueError("missing JSON")
            prediction = json.loads(re.sub(r"//[^\n]*", "", block.group(0)))
            for (field, sub), (_, scale) in benchmark["ACTUAL"].items():
                value = prediction[field][sub] if sub else prediction[field]
                if type(value) is not int or not 0 <= value <= scale:
                    raise ValueError(f"invalid value for {field}")
            for field in benchmark["CHOICE"]:
                if not isinstance(prediction[field], str):
                    raise ValueError(f"invalid choice for {field}")
        except (KeyError, ValueError, TypeError) as error:
            rejected.append([model, identity, str(error)])
        else:
            predictions[model].append(prediction)
    rows = []
    for (field, sub), (actual, scale) in benchmark["ACTUAL"].items():
        items = [f"{field}.{sub}" if sub else field, f"{actual}/{scale}"]
        for entries in predictions.values():
            values = [p[field][sub] if sub else p[field] for p in entries]
            if len(values) == 3:
                mid = median(values)
                result = "expected" if abs(mid - actual) <= 0.1 * scale else "surprising"
                items.append(f"{mid:g} ({min(values)}–{max(values)}), {result}")
            else:
                items.append(f"— ({len(values)}/3)")
        rows.append(items)
    for field, right in benchmark["CHOICE"].items():
        items = [field, right]
        for entries in predictions.values():
            correct = sum(p[field] == right for p in entries)
            result = "expected" if correct >= 2 else "surprising"
            items.append(f"{correct}/3, {result}" if len(entries) == 3 else f"— ({len(entries)}/3)")
        rows.append(items)
    table(("Question", "Measured", *predictions), rows)
    if rejected:
        table(("Model", "Session", "Unusable prediction"), rejected)
    print("These predictions target the historical Claude experiment in the original prompt. "
          "The original expected/surprising thresholds apply.\n")


def main(root):
    ref = joined(root, "scores_reference.csv")
    ind = joined(root, "scores_independent.csv")
    full = {r["run_id"]: r for r in read(root / "full_suite.csv")}
    raw = {r["run_id"]: json.loads((root / "runs" / r["run_id"] / "meta.json").read_text()) for r in ref}
    pred = read(root / "predictions/key.csv")
    print("## Second Codex CLI replication\n")
    print("[Preregistration](CODEX-PREREGISTRATION-2.md). [Run key](results/codex-2/key.csv). "
          "[Reference scores](results/codex-2/scores_reference.csv). [Independent scores](results/codex-2/scores_independent.csv).\n")
    progress = []
    for phase, (repeats, cells) in PHASES.items():
        bucket = select(pred if phase == "D" else ref, phase=phase)
        groups = list(dict.fromkeys(cell[0] for cell in cells))
        for model in groups:
            rows = select(bucket, model=model)
            meta = [json.loads((root / "predictions/runs" / r["run_id"] / "meta.json").read_text()) if phase == "D"
                    else raw[r["run_id"]] for r in rows]
            completed = sum(r["status"] == 0 and r["finished"] for r in meta)
            planned = sum(cell[0] == model for cell in cells) * repeats
            progress.append([phase, LABEL.get(model, model), completed, len(rows), planned,
                             sum(m["quota"] for m in meta), sum(m["status"] == "timeout" for m in meta)])
    table(("Phase", "Requested model", "Complete", "Recorded", "Planned", "Quota signals", "Timeouts"), progress)
    strict_ref = [{**r, "full": full[r["run_id"]]["reference"]} for r in select(ref, phase="A")]
    strict_ind = [{**r, "full": full[r["run_id"]]["independent"]} for r in select(ind, phase="A")]
    stale(strict_ref, select(ref, phase="A"), strict_ind)
    generalization(read(root / "rescore_conflict.csv"), select(ref, phase="B"), select(ind, phase="B"))
    show_c(select(ref, phase="C"), select(ind, phase="C"))
    show_predictions(root, pred)
    print("### Scorer agreement and limits\n")
    other = {r["run_id"]: r for r in ind}
    pairs = [(r, other[r["run_id"]]) for r in valid(ref) if other[r["run_id"]]["finished"] == "True"]
    check_fields = ("c1", "c2", "c3")
    mismatches = [(a["run_id"], a["phase"], a["task"], field, a[field], b[field])
                  for a, b in pairs for field in check_fields if a[field] != b[field]]
    print(f"The two scorers agreed on {3 * len(pairs) - len(mismatches)}/{3 * len(pairs)} original task checks "
          "among sessions they both considered complete.\n")
    if mismatches:
        table(("Run ID", "Phase", "Task", "Check", "Reference", "Independent"), mismatches)
    strict_diff = [(r["run_id"], r["reference"], r["independent"])
                   for r in full.values() if r["reference"] != r["independent"]]
    if strict_diff:
        table(("Run ID", "Full suite, reference", "Full suite, independent"), strict_diff)
    print("Wilson 95% intervals describe binary outcomes. Exact two-sided Fisher tests also use binary session outcomes. "
          "They do not treat correlated task checks as independent. The endpoint thresholds are separate from p values. "
          "Secondary comparisons are descriptive and have no multiplicity correction.\n")
    print("The native Codex transcript cannot independently attest the served model. The key records the requested models. "
          "The harness and model vendor change together in the historical comparison. "
          "GPT received project instructions in AGENTS.md, while Claude received its project instructions in CLAUDE.md. "
          "A local prompt-input check confirmed that the stale rule appeared in automatic context only when present in AGENTS.md. "
          "The C guide treatment also differs in how the personal guide is delivered. Repeated sessions use small fixed tasks.\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scored_run_root", type=Path)
    main(parser.parse_args().scored_run_root)
