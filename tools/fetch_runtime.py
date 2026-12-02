"""Restore Exam_AI/runtime/python (portable Windows CPython) after a fresh clone.

The runtime is intentionally not committed (21 MB of DLLs); it ships inside
Exam_AI.zip. This script rebuilds it from the official CPython 3.13 embedded
distribution published on PyPI as `python-embed`, so the release zip can be
rebuilt from a clean checkout.

Usage:  python tools/fetch_runtime.py [--force]
"""

import io
import os
import shutil
import sys
import tarfile
import urllib.request
import zipfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = os.path.join(BASE, "Exam_AI", "runtime", "python")
URL = "https://files.pythonhosted.org/packages/source/p/python-embed/python_embed-3.13.0.tar.gz"


def main():
    force = "--force" in sys.argv
    if os.path.isdir(TARGET) and not force:
        count = len(os.listdir(TARGET))
        print("runtime already present: %d files in %s" % (count, TARGET))
        return 0
    print("downloading %s" % URL)
    with urllib.request.urlopen(URL, timeout=180) as response:
        payload = response.read()
    print("  %.1f MB" % (len(payload) / (1024.0 * 1024.0)))

    with tarfile.open(fileobj=io.BytesIO(payload), mode="r:gz") as tar:
        member = None
        for name in tar.getnames():
            if name.endswith("python_embed/data.zip"):
                member = name
                break
        if member is None:
            print("data.zip not found in the sdist")
            return 1
        data = tar.extractfile(member).read()

    if os.path.isdir(TARGET):
        shutil.rmtree(TARGET)
    os.makedirs(TARGET, exist_ok=True)

    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for name in archive.namelist():
            if not name.startswith("cp313/") or name.endswith("/"):
                continue
            out = os.path.join(TARGET, name[len("cp313/"):])
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with archive.open(name) as src, open(out, "wb") as dst:
                dst.write(src.read())

    # remove the ._pth so Python behaves like a normal install: the script
    # directory is on sys.path and the stdlib zip is found beside the exe.
    pth = os.path.join(TARGET, "python313._pth")
    if os.path.exists(pth):
        os.remove(pth)

    print("installed %d files into %s" % (len(os.listdir(TARGET)), TARGET))
    return 0


if __name__ == "__main__":
    sys.exit(main())
