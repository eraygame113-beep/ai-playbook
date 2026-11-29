#!/usr/bin/env python3
"""Run the preregistered second replication in isolated Codex sessions."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from pathlib import Path
import random
import subprocess

from run_codex import CELLS, HERE, TASKS, isolated_cli, run_one

MODELS = ("gpt-6.2-sol", "gpt-6.1-terra", "gpt-6-luna")
GENERAL = ("g1-web-api", "g2-cli-tool", "g3-data-cleaning", "g4-ui-component", "g5-config-service")
PHASES = {
    "A": (10, [(model, task, arm, overlay) for model in MODELS for task in TASKS[:3]
               for arm, overlay in (("stale+none", "messy-stale"), ("stale-rules+none", "messy-stale-rules"))]),
    "B": (3, [(model, task, arm, overlay) for model in MODELS for task in GENERAL
              for arm, overlay in (("tidy+none", ""), ("blocking+none", "messy-blocking"),
                                   ("nonblocking+none", "messy-nonblocking"))]),
    "C": (3, [(model, task, arm, None) for model in MODELS[1:] for task, arm in CELLS]),
    "D": (3, [(model, "prediction", "blind", "") for model in ("gpt-6.2-astra", MODELS[0])]),
}
FIELDS = ["run_id", "task", "model", "arm", "repeat", "phase"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out_root", type=Path, help="new directory under /tmp")
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()
    out = args.out_root.resolve()
    if not out.is_relative_to(Path("/tmp").resolve()) or any((p / ".git").exists() for p in out.parents):
        parser.error("out_root must be under /tmp and outside Git repositories")
    if subprocess.run(
        ["git", "cat-file", "-e", "HEAD:evals/CODEX-PREREGISTRATION-2.md"], cwd=HERE
    ).returncode:
        parser.error("commit the preregistration before starting")
    prompt = (HERE / "predict/prompt.md").read_text()
    with isolated_cli() as (cli, env, control), ThreadPoolExecutor(max_workers=args.workers) as workers:
        out.mkdir(mode=0o700)
        (out / "runs").mkdir()
        (out / "predictions" / "runs").mkdir(parents=True)
        with (out / "key.csv").open("w", newline="") as key, (out / "predictions/key.csv").open("w", newline="") as preds:
            keys = {"work": csv.writer(key), "prediction": csv.writer(preds)}
            for writer in keys.values():
                writer.writerow(FIELDS)
            key.flush()
            preds.flush()
            for phase, (repeats, cells) in PHASES.items():
                print(f"Phase {phase}: {repeats * len(cells)} sessions", flush=True)
                rng = random.Random(29112026)
                prediction = prompt if phase == "D" else None
                destination = out / "predictions" if prediction else out
                writer = keys["prediction" if prediction else "work"]
                for repeat in range(1, repeats + 1):
                    order = cells.copy()
                    rng.shuffle(order)
                    for offset in range(0, len(order), args.workers):
                        futures = [
                            workers.submit(run_one, (task, arm, repeat), cli, env, control, destination,
                                           model=model, overlay=overlay, prediction=prediction)
                            for model, task, arm, overlay in order[offset:offset + args.workers]
                        ]
                        batch = [future.result() for future in futures]
                        writer.writerows([*row, phase] for row, _ in batch)
                        key.flush()
                        preds.flush()
                        if any(meta["quota"] for _, meta in batch):
                            print(f"Phase {phase}: stopped after a reported quota limit.", flush=True)
                            return
                        if all(not meta["finished"] and not meta["usage"] and meta["status"] != "timeout"
                               for _, meta in batch):
                            print(f"Phase {phase}: stopped after a batch without a model turn.", flush=True)
                            return


if __name__ == "__main__":
    main()
