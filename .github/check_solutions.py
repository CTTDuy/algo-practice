"""Run every solution.py and exit with 1 if any of them fails.

The solutions print FAIL but still exit with 0, so the output has to be read too.
"""
import re
import subprocess
import sys
from pathlib import Path


def problem(path):
    """Return what went wrong, or None if every test in the file passed."""
    try:
        run = subprocess.run([sys.executable, str(path)], capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        return "took longer than 60 seconds"
    print(run.stdout + run.stderr)
    if run.returncode:
        return f"exit code {run.returncode}"
    lines = [line for line in run.stdout.splitlines() if line.strip()]
    if any(line.startswith("FAIL") for line in lines):
        return "a test failed"
    last = lines[-1] if lines else ""
    count = re.fullmatch(r"(\d+)/(\d+) passed", last)
    if count and count[1] == count[2] != "0":
        return None
    if re.fullmatch(r"\w+: ALL PASS \([1-9]\d* suites\)", last):
        return None
    return f"no passing summary on the last line: {last!r}"


def main():
    paths = sorted(Path(__file__).resolve().parents[1].glob("[0-9]*/solution.py"))
    bad = {}
    for path in paths:
        print(f"=== {path.parent.name}")
        reason = problem(path)
        if reason:
            bad[path.parent.name] = reason
    print(f"{len(paths) - len(bad)}/{len(paths)} solutions passed")
    for name, reason in bad.items():
        print(f"  {name}: {reason}")
    return 1 if bad or not paths else 0


if __name__ == "__main__":
    sys.exit(main())
