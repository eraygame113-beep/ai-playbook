#!/usr/bin/env python3
"""Copy an internally consistent view of completed batches for scoring."""
import argparse
import csv
from pathlib import Path
import re
import shutil


def snapshot(source, destination):
    with (source / "key.csv").open(newline="") as key:
        reader = csv.DictReader(key)
        rows = list(reader)
    (destination / "runs").mkdir(parents=True)
    with (destination / "key.csv").open("w", newline="") as key:
        writer = csv.DictWriter(key, fieldnames=reader.fieldnames)
        writer.writeheader()
        for row in rows:
            run_id = row["run_id"]
            if not re.fullmatch(r"[a-f0-9]{8}", run_id):
                raise ValueError("invalid run ID")
            shutil.copytree(source / "runs" / run_id, destination / "runs" / run_id, symlinks=True)
            writer.writerow(row)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    snapshot(args.source, args.destination)
    snapshot(args.source / "predictions", args.destination / "predictions")
