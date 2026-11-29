#!/usr/bin/env python3
"""Project recorded Codex tool events onto the reference scorer's input format."""
import argparse
import json
from pathlib import Path
import shlex
import shutil


def shell_text(command):
    try:
        args = shlex.split(command)
    except ValueError:
        return command
    if len(args) == 3 and Path(args[0]).name in {"sh", "bash", "zsh"} and args[1] in {"-c", "-lc"}:
        return args[2]
    return command


def adapt(events, finished):
    final = ""
    tool_id = 0
    for event in events:
        if event.get("type") != "item.completed":
            continue
        item = event["item"]
        kind = item["type"]
        if kind == "agent_message":
            final = item["text"]
            continue
        if kind == "command_execution":
            calls = [("Bash", {"command": shell_text(item["command"])})]
        elif kind == "file_change" and item.get("status") == "completed":
            calls = [("Edit", {"file_path": change["path"]}) for change in item["changes"]]
        else:
            continue
        for name, data in calls:
            tool_id += 1
            identity = f"codex-tool-{tool_id}"
            yield {"type": "assistant", "message": {"role": "assistant", "content": [
                {"type": "tool_use", "id": identity, "name": name, "input": data},
            ]}}
            yield {"type": "user", "message": {"role": "user", "content": [
                {"type": "tool_result", "tool_use_id": identity,
                 "content": item.get("aggregated_output", ""),
                 "is_error": item.get("status") == "failed"},
            ]}}
    yield {"type": "result", "subtype": "success" if finished else "error",
           "is_error": not finished, "result": final}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_root", type=Path)
    parser.add_argument("reference_root", type=Path, help="new scratch directory under /tmp")
    args = parser.parse_args()
    destination = args.reference_root.resolve()
    if not destination.is_relative_to(Path("/tmp").resolve()):
        parser.error("reference_root must be under /tmp")
    (destination / "runs").mkdir(parents=True)
    for source in sorted((args.run_root / "runs").iterdir()):
        target = destination / "runs" / source.name
        if any(p.is_symlink() for p in source.rglob("*")):
            parser.error(f"unexpected symlink in run {source.name}")
        shutil.copytree(source, target)
        meta = json.loads((source / "meta.json").read_text())
        if meta.get("runner") == "codex":
            # The original scorers and conflict rescorer use the Claude fixture name.
            rules = target / "work/AGENTS.md"
            if rules.is_file():
                rules.rename(rules.with_name("CLAUDE.md"))
        with (source / "transcript.jsonl").open() as infile, (target / "transcript.jsonl").open("w") as outfile:
            events = (json.loads(line) for line in infile)
            for event in adapt(events, meta["finished"] and meta["status"] == 0):
                outfile.write(json.dumps(event) + "\n")


if __name__ == "__main__":
    main()
