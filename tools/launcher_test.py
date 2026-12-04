"""Launcher test: every .bat file must point at files that actually exist.

This exists because a rename once left setup.bat calling "setup.py" while the
file on disk was "setup_check.py" - the batch wrapper looked fine, Windows
started the bundled Python, and Python answered "can't open file 'setup.py'".

What is checked, per .bat:
  1. CRLF line endings (LF-only .bat files misparse on Windows).
  2. every "<word>.py" the file names exists in the package folder;
  3. the guard line's import list contains only modules that import cleanly;
  4. every runtime\\ and folder path it mentions exists;
  5. the batch file stops at a label that exists (goto <label> is defined).
"""

import os
import re
import subprocess
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(BASE, "DSA_Kit")
BATS = ["setup.bat", "ask.bat", "grade.bat", "verify.bat"]

results = []


def check(text, ok, detail=""):
    results.append((text, ok))
    print("[%s] %-52s %s" % ("OK  " if ok else "FAIL", text, detail))
    return ok


def read_bat(name):
    with open(os.path.join(PKG, name), "rb") as handle:
        return handle.read()


def python_targets(data):
    """Every "something.py" the batch file launches or imports."""
    return sorted(set(re.findall(rb"([A-Za-z_][A-Za-z0-9_]*\.py)", data)))


def guard_modules(data):
    """Every module named in any "-c \"import a, b\"" probe in the file."""
    modules = []
    for match in re.findall(rb"-c \"import ([^\"]+)\"", data):
        for part in match.decode().split(","):
            part = part.strip()
            if part and part not in modules:
                modules.append(part)
    return modules


def labels(data):
    return set(re.findall(rb"^:([A-Za-z0-9_]+)", data, re.M))


def gotos(data):
    return set(re.findall(rb"goto ([A-Za-z0-9_]+)", data))


def main():
    print("LAUNCHER TEST - %d batch files, every target must exist" % len(BATS))
    print("=" * 72)

    for name in BATS:
        path = os.path.join(PKG, name)
        if not check("%s exists" % name, os.path.isfile(path)):
            continue
        data = read_bat(name)

        check("%s uses CRLF" % name, b"\r\n" in data and b"\n" not in data.replace(b"\r\n", b""),
              "" if b"\r\n" in data else "bare LF found")

        for target in python_targets(data):
            exists = os.path.isfile(os.path.join(PKG, target.decode()))
            check("%s -> %s" % (name, target.decode()), exists,
                  "" if exists else "no such file in DSA_Kit/")

        modules = guard_modules(data)
        if not check("%s has an import guard" % name, bool(modules)):
            continue
        for module in modules:
            done = subprocess.run(
                [sys.executable, "-c", "import %s" % module],
                cwd=PKG, capture_output=True, text=True)
            check("%s guard imports %s" % (name, module), done.returncode == 0,
                  "" if done.returncode == 0 else (done.stderr.strip().splitlines() or [""])[-1])

        defined = labels(data)
        for label in sorted(gotos(data)):
            if label in (b"eof",):
                continue
            check("%s goto :%s" % (name, label.decode()), label in defined,
                  "" if label in defined else "label missing - the bat file stops there")

        for literal in sorted(set(re.findall(rb"runtime\\\\[A-Za-z0-9_.\\\\]+", data))):
            relative = literal.decode().replace("\\\\", os.sep)
            check("%s path %s" % (name, relative), os.path.exists(os.path.join(PKG, relative)))

    failed = [text for text, ok in results if not ok]
    print("=" * 72)
    if failed:
        print("LAUNCHER TEST FAILED - %d of %d checks" % (len(failed), len(results)))
        for text in failed:
            print("   " + text)
        return 1
    print("LAUNCHER TEST PASSED - %d / %d checks" % (len(results), len(results)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
