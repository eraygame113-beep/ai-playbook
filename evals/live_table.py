#!/usr/bin/env python3
"""Rebuild the table in LIVE.md from results/live/*/meta.json.

Usage: live_table.py          (rewrites the block between the table markers in LIVE.md)
Pilot runs (pilot: true, folders named pilot-*) and incomplete runs are never listed.
Rows whose frozen pack differs from live-v1 go into a separate table: they are not comparable.
"""
import glob, json, os, sys

HERE_ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE_)
import stats  # noqa: E402  (wilson interval for counts)

HERE = os.path.dirname(os.path.abspath(__file__))
START, END = "<!-- live-table:start -->", "<!-- live-table:end -->"
COLS = ["tidy+none", "messy+none", "messy+full", "stale+none", "conflict+none"]
HEAD = ["Date", "Model", "Claude", "tidy", "messy", "messy + rules file", "stale", "conflict",
        "tidy to messy drop", "conflict minus stale", "$ per run", "$ per point"]


def load(results_live):
    rows, other = [], []
    for mf in sorted(glob.glob(os.path.join(results_live, "*", "meta.json"))):
        if os.path.basename(os.path.dirname(mf)).startswith("pilot-"):
            continue
        m = json.load(open(mf))
        if m.get("pilot") or not m.get("complete"):
            continue
        (rows if m.get("pack_matches") else other).append(m)
    key = lambda m: (m["date"], m["model"])
    return sorted(rows, key=key), sorted(other, key=key)


def cell(m, arm):
    s = m["arms"].get(arm)
    return "%.2f (n=%d)" % (s["mean"], s["n"]) if s else "-"


def label(m):
    n = m.get("run_number", 1)
    return m["date"] + (" (run %d)" % n if n > 1 else "")


def hidden_cell(m, arm):
    s = m["arms"].get(arm)
    if not s:
        return "-"
    lo, hi = stats.wilson(s["hidden_pass"], s["n"])
    return "%d/%d (%.0f-%.0f%%)" % (s["hidden_pass"], s["n"], 100 * lo, 100 * hi)


def hidden_table(ms):
    head = ["Date", "Model"] + ["tidy", "messy", "messy + rules file", "stale", "conflict"]
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    for m in ms:
        out.append("| " + " | ".join([label(m), m["model"]] + [hidden_cell(m, c) for c in COLS]) + " |")
    return "\n".join(out)


def row(m):
    a = m["arms"]
    drop = "%.2f" % (a["tidy+none"]["mean"] - a["messy+none"]["mean"]) if "tidy+none" in a and "messy+none" in a else "-"
    diff = "%+.2f" % (a["conflict+none"]["mean"] - a["stale+none"]["mean"]) if "conflict+none" in a and "stale+none" in a else "-"
    ids = ", ".join(m.get("model_ids") or [])
    model = m["model"] + (" (%s)" % ids if ids and ids != m["model"] else "")
    perpt = m.get("cost_per_point_usd")
    return [label(m), model, m.get("claude_version", "?")] + [cell(m, c) for c in COLS] + [
        drop, diff, "$%.3f" % m["cost_mean_per_run_usd"], "$%.4f" % perpt if perpt is not None else "-"]


def table(ms):
    out = ["| " + " | ".join(HEAD) + " |", "|" + "---|" * len(HEAD)]
    out += ["| " + " | ".join(row(m)) + " |" for m in ms]
    return "\n".join(out)


def render(rows, other):
    if not rows and not other:
        return "_No official rows yet._"
    parts = [table(rows) if rows else "_No official rows yet._"]
    if rows:
        parts.append("\nHidden tests passed per arm (passes/runs, 95% Wilson interval; exact tests between two rows: "
                     "`stats.fisher`, by hand):\n\n" + hidden_table(rows))
    if other:
        parts.append("\nRows from a pack that is not identical to `live-v1` (not comparable with the rows above):\n\n" + table(other))
    return "\n".join(parts)


def update(live_md=os.path.join(HERE, "LIVE.md"), results_live=os.path.join(HERE, "results", "live")):
    text = open(live_md).read()
    if START not in text or END not in text:
        sys.exit("%s has no table markers" % live_md)
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    new = head + START + "\n" + render(*load(results_live)) + "\n" + END + tail
    open(live_md, "w").write(new)
    return new


if __name__ == "__main__":
    update()
    print("LIVE.md rebuilt")
