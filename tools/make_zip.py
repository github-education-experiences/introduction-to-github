"""Build Exam_AI.zip from the Exam_AI folder.

Only the files a student needs are packed: the launchers, the four Python
modules, the vault and the docs. Generated answers, reports and caches are
skipped, so the zip is exactly the clean folder that is handed over.

Usage:  python tools/make_zip.py [output.zip]
"""

import os
import sys
import zipfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(BASE, "Exam_AI")
SKIP_DIRS = {"answers", "__pycache__", ".git", "model", "engine"}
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
            files.append((full, os.path.join("Exam_AI", os.path.relpath(full, SOURCE))))
    return files


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, "Exam_AI.zip")
    files = collect()
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for full, arc in files:
            archive.write(full, arc)
    size = os.path.getsize(target)
    print("files  : %d" % len(files))
    print("zip    : %s" % target)
    print("size   : %.2f MB (%d bytes)" % (size / (1024.0 * 1024.0), size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
