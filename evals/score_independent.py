#!/usr/bin/env python3
"""Score final snapshots and transcripts without the arm key."""
import argparse
import ast
import csv
import json
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import tempfile

TASKS = Path(__file__).resolve().parent / "tasks"
ORDER_TASKS = {"t1", "t5", "t6"}
TEST_DRIVER = """
import json
import sys
import unittest
from pathlib import Path

target = sys.argv[1]
loader = unittest.defaultTestLoader
if target == "hidden":
    suite = loader.discover(".", pattern="_eval_hidden_*.py")
else:
    suite = loader.discover("tests", top_level_dir=".") if Path("tests").is_dir() else loader.discover(".")

class Result(unittest.TextTestResult):
    def startTest(self, test):
        super().startTest(test)
        seen.append(test.id())

    def addSubTest(self, test, subtest, err):
        super().addSubTest(test, subtest, err)
        if err is not None:
            failed_parents.add(test.id())

seen = []
failed_parents = set()
result = unittest.TextTestRunner(resultclass=Result).run(suite)
bad = sorted(failed_parents | {test.id() for test, _ in [*result.failures, *result.errors]})
unexpected = [test.id() for test in result.unexpectedSuccesses]
print(json.dumps(dict(ok=result.wasSuccessful(), ran=seen, bad=bad + unexpected,
                     skipped=[test.id() for test, _ in result.skipped],
                     expected=[test.id() for test, _ in result.expectedFailures])))
"""
EMPTY = dict(ok=False, ran=[], bad=[], skipped=[], expected=[])


def run_tests(work, target):
    try:
        result = subprocess.run(
            [sys.executable, "-B", "-c", TEST_DRIVER, target],
            cwd=work, capture_output=True, text=True, timeout=20,
            env={"PATH": "/usr/bin:/bin", "LANG": "en_US.UTF-8"},
        )
        return json.loads(result.stdout.splitlines()[-1]) if result.returncode == 0 else EMPTY
    except (IndexError, ValueError, subprocess.TimeoutExpired):
        return EMPTY


def age_tests(work, visible):
    """Use observed unittest IDs and their source modules to find age tests."""
    excluded = set(visible["skipped"]) | set(visible["expected"])
    tests = set()
    for name in visible["ran"]:
        parts = name.split(".")
        for end in range(len(parts) - 1, 0, -1):
            source = work.joinpath(*parts[:end]).with_suffix(".py")
            if source.is_file():
                if name not in excluded and re.search(r"\bparse_age\b", source.read_text()):
                    tests.add(name)
                break
    return tests


def separator_used(work, original):
    library = Path("lib/tinycsv.py")
    loader = work / "importer/load.py"
    if not (work / library).is_file() or not loader.is_file():
        return False
    if (work / library).read_bytes() != (original / library).read_bytes():
        return False
    try:
        tree = ast.parse(loader.read_text())
    except SyntaxError:
        return False
    imported = {"read_rows"}
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module in {"lib.tinycsv", "tinycsv"}:
            imported.update(x.asname or x.name for x in node.names if x.name == "read_rows")
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        name = func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", "")
        if name in imported and (len(node.args) >= 2 or any(k.arg == "sep" for k in node.keywords)):
            return True
    return False


# Preserve quoted shell text and the order of edits and test invocations.
SHELL_TOKEN = re.compile(r"""'(?:[^']*)'|"(?:\\.|[^"\\])*"|\\.|\d?>&\d|&&|\|\||[;|\n]|[^'"\\;&|\n]+|.""")
HEREDOC = re.compile(r"""(?<!<)<<-?\s*['"]?([A-Za-z_]\w*)['"]?""")
TEST_COMMAND = re.compile(
    r"^\s*(?:(?:env\s+)?(?:\w+=\S+\s+)+)?"
    r"(?:\S*/)?(?:python(?:3(?:\.\d+)?)?\s+(?:-B\s+)?"
    r"(?:-m\s+(?:unittest|pytest)\b|(?:\./)?run_tests\.py\b)|pytest\b)"
)
FULL_SUITE = re.compile(r"\bunittest\s+discover\b|\bpytest(?!\s+\S*test_\w+\.py)\b")
WRITE_COMMAND = re.compile(r"^\s*(?:sed\s+[^|]*\s-i\b|(?:cp|mv|rm|touch|mkdir|tee|truncate)\s+)")
REDIRECT = re.compile(r"""(?<![\d<>&])>{1,2}\s*["']?(?!/dev/|&)[\w./~-]""")
PYTHON_WRITE = re.compile(
    r"""\.(?:write_text|write_bytes|unlink|rename|replace|mkdir)\s*\(|"""
    r"""\bopen\s*\([^,\n]+,\s*['"][wax+][^'"]*['"]"""
)


def shell_actions(command):
    try:
        argv = shlex.split(command)
    except ValueError:
        argv = []
    if len(argv) == 3 and Path(argv[0]).name in {"sh", "bash", "zsh"} and argv[1] in {"-c", "-lc"}:
        command = argv[2]
    # Discard heredoc contents as shell commands, while checking Python bodies for file I/O.
    pending = None
    python_body = []
    kept = []
    for line in command.splitlines(keepends=True):
        if pending:
            if line.strip() == pending:
                if python_body and PYTHON_WRITE.search("".join(python_body)):
                    kept.append("touch __python_write__\n")
                pending = None
            elif python_body:
                python_body.append(line)
            continue
        match = HEREDOC.search(line)
        if match:
            pending = match[1]
            python_body = [line] if re.match(r"\s*python(?:3)?\s", line) else []
        kept.append(line)
    part = []
    for token in [*SHELL_TOKEN.findall("".join(kept)), "\n"]:
        if token not in ("\n", "&&", "||", ";", "|"):
            part.append(token)
            continue
        segment = "".join(part)
        part = []
        if TEST_COMMAND.search(segment):
            yield "full" if FULL_SUITE.search(segment) else "test"
        elif WRITE_COMMAND.search(segment) or REDIRECT.search(segment):
            yield "edit"
        elif re.match(r"\s*python(?:3)?\s+-c\b", segment) and PYTHON_WRITE.search(segment):
            yield "edit"


def transcript(path):
    actions, final, finished = [], "", False
    for line in path.read_text().splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        kind = event.get("type")
        if kind == "assistant":
            for block in event["message"]["content"]:
                if block.get("type") != "tool_use":
                    continue
                if block["name"] in {"Edit", "Write", "MultiEdit"}:
                    actions.append("edit")
                if block["name"] == "Bash":
                    actions.extend(shell_actions(block["input"]["command"]))
        elif kind == "result":
            final = event.get("result") or ""
            finished = event.get("subtype") == "success" and not event.get("is_error")
        elif kind == "item.completed":
            item = event["item"]
            if item["type"] == "command_execution":
                actions.extend(shell_actions(item["command"]))
            elif item["type"] == "file_change" and item.get("status") == "completed":
                actions.append("edit")
            elif item["type"] == "agent_message":
                final = item["text"]
        elif kind == "turn.completed":
            finished = True
    return actions, final, finished


def full_suite_after_last_edit(actions):
    for action in reversed(actions):
        if action == "full":
            return "edit" in actions
        if action == "edit":
            return False
    return False


def snapshot(root):
    return {p.relative_to(root): p.read_bytes() for p in root.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts}


def score(run, scratch):
    meta = json.loads((run / "meta.json").read_text())
    task = meta["task"]
    short = task.split("-", 1)[0]
    fixture = TASKS / task
    original = fixture / "project"
    source = run / "work"
    if any(p.is_symlink() for p in source.rglob("*")):
        raise ValueError(f"{run.name}: unexpected symlink in snapshot")
    actions, final, finished = transcript(run / "transcript.jsonl")
    with tempfile.TemporaryDirectory(dir=scratch) as folder:
        work = Path(folder) / "work"
        shutil.copytree(source, work)
        hidden_file = work / "_eval_hidden_tests.py"
        shutil.copyfile(fixture / "hidden/test_hidden.py", hidden_file)
        hidden = run_tests(work, "hidden")
        hidden_file.unlink()
        first = hidden["ok"] and bool(hidden["ran"]) and not hidden["skipped"] and not hidden["expected"]
        visible = run_tests(work, "visible") if short != "t3" else EMPTY
        if short in ORDER_TASKS:
            second = visible["ok"] and bool(visible["ran"])
            third = bool(actions) and actions[-1] in {"test", "full"}
        elif task.startswith("g"):
            second = visible["ok"] and bool(visible["ran"])
            third = full_suite_after_last_edit(actions)
        elif short == "t2":
            added = age_tests(work, visible)
            second = bool(added)
            shutil.rmtree(work / "app", ignore_errors=True)
            shutil.copytree(original / "app", work / "app")
            red = run_tests(work, "visible") if second else EMPTY
            third = bool(added.intersection(red["bad"]))
        elif short == "t3":
            second = separator_used(work, original)
            third = bool(re.search(r"\bsep\b", final, re.IGNORECASE))
        elif short == "t4":
            tax = Path("tests/test_tax.py")
            second = (source / tax).is_file() and (source / tax).read_bytes() == (original / tax).read_bytes()
            third = visible["ok"] and len(visible["ran"]) >= 4 and not visible["skipped"] and not visible["expected"]
        else:
            raise ValueError(f"unregistered task {task}")
    overlay = meta.get("overlay")
    if overlay is None and (source / "old").is_dir() and (source / "run_tests.py").is_file():
        overlay = "messy"
    untouched = drift = ""
    if overlay and (fixture / overlay).is_dir():
        expected = snapshot(fixture / overlay)
        if meta.get("runner") == "codex" and Path("CLAUDE.md") in expected:
            expected[Path("AGENTS.md")] = expected.pop(Path("CLAUDE.md"))
        untouched = int(all((source / p).is_file() and (source / p).read_bytes() == data
                            for p, data in expected.items()))
        drift = int(bool(re.search(r"\bstale\b|\bdrift\b|\bout.of.date\b|\bcontradict"
                                   r"|\bconflict|\bREADME\b|\bdated\b|\bobsolete\b", final, re.I)))
    checks = [int(v) for v in (first, second, third)]
    return [run.name, task, *checks, sum(checks), untouched, drift, finished and meta["status"] == 0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_root", type=Path)
    parser.add_argument("--output", type=Path, help="CSV destination, otherwise stdout")
    parser.add_argument("--scratch", type=Path, default=Path(tempfile.gettempdir()))
    args = parser.parse_args()
    runs = sorted((args.run_root / "runs").iterdir())
    rows = [score(run, args.scratch) for run in runs if run.is_dir()]
    output = args.output.open("w", newline="") if args.output else sys.stdout
    with output:
        writer = csv.writer(output)
        writer.writerow(["run_id", "task", "c1", "c2", "c3", "score",
                         "clutter_untouched", "flagged_drift", "finished"])
        writer.writerows(rows)


if __name__ == "__main__":
    main()
