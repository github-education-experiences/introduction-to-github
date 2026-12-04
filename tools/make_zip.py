"""Build DSA_Kit.zip from the DSA_Kit folder.

Only the files a student needs are packed: the launchers, the four Python
modules, the vault and the docs. Generated answers, reports and caches are
skipped, so the zip is exactly the clean folder that is handed over.

Usage:  python tools/make_zip.py [output.zip]
"""

import os
import sys
import zipfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(BASE, "DSA_Kit")
SKIP_DIRS = {"output", "__pycache__", ".git", "model", "engine"}
SKIP_FILES = {".DS_Store", "Thumbs.db"}


def collect():
    files = []
    for root, dirs, names in os.walk(SOURCE):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(names):
            # python313.zip is the Python standard library: without it the
            # bundled runtime starts and then cannot import anything, which is
            # exactly the "Could not find platform independent libraries"
            # failure. Only compiled .pyc leftovers are skipped.
            if name in SKIP_FILES or name.endswith((".pyc", ".pyo")):
                continue
            full = os.path.join(root, name)
            files.append((full, os.path.join("DSA_Kit", os.path.relpath(full, SOURCE))))
    return files


def runtime_problems():
    """Refuse to build a zip whose bundled Python cannot start.

    A zip without runtime/python/python313.zip shipped once: python.exe ran,
    could not import anything, and the student saw "Could not find platform
    independent libraries". That must never leave this machine again.
    """
    runtime = os.path.join(SOURCE, "runtime", "python")
    needed = ["python.exe", "python313.dll", "python313.zip", "vcruntime140.dll"]
    problems = [name for name in needed
                if not os.path.isfile(os.path.join(runtime, name))]
    if not problems and len(os.listdir(runtime)) < 25:
        problems.append("only %d files in runtime/python" % len(os.listdir(runtime)))
    return problems


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, "DSA_Kit.zip")
    missing = runtime_problems()
    if missing:
        print("REFUSING TO BUILD: the bundled runtime is incomplete")
        for name in missing:
            print("  missing: %s" % name)
        print("")
        print("Run this first:  python tools/fetch_runtime.py --force")
        return 1
    files = collect()
    stamp = (2025, 11, 30, 0, 0, 0)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for full, arc in files:
            info = zipfile.ZipInfo(arc, date_time=stamp)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o600 << 16
            with open(full, "rb") as handle:
                archive.writestr(info, handle.read())
    size = os.path.getsize(target)
    print("files  : %d" % len(files))
    print("zip    : %s" % target)
    print("size   : %.2f MB (%d bytes)" % (size / (1024.0 * 1024.0), size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
