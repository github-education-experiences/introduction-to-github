"""Package test: the zip must carry a runtime that can actually start.

The first handover shipped `runtime/python/python.exe` without
`python313.zip` - the standard library.  python.exe then started and printed

    Could not find platform independent libraries <prefix>

and nothing could import anything.  This test fails if that ever happens again,
and it also checks the launchers that protect the student from it.

Usage:  python tools/package_test.py [path/to/DSA_Kit.zip]
"""

import io
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT = os.path.join(ROOT, "DSA_Kit.zip")

REQUIRED = [
    "DSA_Kit/runtime/python/python.exe",
    "DSA_Kit/runtime/python/python313.dll",
    "DSA_Kit/runtime/python/python313.zip",
    "DSA_Kit/runtime/python/vcruntime140.dll",
    "DSA_Kit/answer.py",
    "DSA_Kit/spec_builder.py",
    "DSA_Kit/notes_writer.py",
    "DSA_Kit/notes_diff.py",
    "DSA_Kit/toolchain.py",
    "DSA_Kit/grade.py",
    "DSA_Kit/setup_check.py",
    "DSA_Kit/verify.py",
    "DSA_Kit/catalog.py",
    "DSA_Kit/asm_catalog.py",
    "DSA_Kit/asm_lint.py",
    "DSA_Kit/asm/001_video_hello_world.asm",
    "DSA_Kit/asm/100_final_banner.asm",
    "DSA_Kit/asm/134_bit_count_array.asm",
    "DSA_Kit/templates/12_heap.cpp",
    "DSA_Kit/templates/16_graph_matrix.cpp",
    "DSA_Kit/templates/29_polynomial.cpp",
    "DSA_Kit/templates/examples/array_marks_class.cpp",
    "DSA_Kit/templates/examples/polynomial_lab.cpp",
    "DSA_Kit/library/INDEX.md",
    "DSA_Kit/ask.bat",
    "DSA_Kit/setup.bat",
    "DSA_Kit/grade.bat",
    "DSA_Kit/verify.bat",
]

STDLIB_MEMBERS = ["encodings/__init__.pyc", "os.pyc", "re/__init__.pyc", "json/__init__.pyc"]


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else DEFAULT
    problems = []
    if not os.path.isfile(target):
        print("FAIL  no zip at %s" % target)
        return 1

    with zipfile.ZipFile(target) as archive:
        names = set(archive.namelist())

        for needed in REQUIRED:
            if needed not in names:
                problems.append("missing from the zip: %s" % needed)

        # every template the keyword mode can hand over
        programs = sorted(name for name in names
                          if name.startswith("DSA_Kit/templates/") and name.endswith(".cpp"))
        if len(programs) < 29:
            problems.append("only %d template programs in the zip (expected 29)" % len(programs))
        scenarios = sorted(name for name in names
                           if name.startswith("DSA_Kit/templates/examples/")
                           and name.endswith(".cpp"))
        if len(scenarios) < 7:
            problems.append("only %d scenario programs in the zip (expected 7)" % len(scenarios))

        # every complete assembly program
        asm = sorted(name for name in names
                     if name.startswith("DSA_Kit/asm/") and name.endswith(".asm"))
        if len(asm) < 134:
            problems.append("only %d assembly programs in the zip (expected 134)" % len(asm))
        for name in asm:
            head = archive.read(name).decode("utf-8", "ignore").splitlines()[:1]
            if not head or not head[0].startswith("; KEYWORDS:"):
                problems.append("%s does not start with ; KEYWORDS:" % name)
                break

        # the standard library itself, and the four modules we import from it
        stdlib = "DSA_Kit/runtime/python/python313.zip"
        if stdlib in names:
            with archive.open(stdlib) as handle:
                data = io.BytesIO(handle.read())
            with zipfile.ZipFile(data) as inner:
                inner_names = set(inner.namelist())
            for member in STDLIB_MEMBERS:
                if member not in inner_names:
                    problems.append("python313.zip lacks %s" % member)

        # every launcher: CRLF, and the guard that tests the runtime first
        for bat in ("ask.bat", "setup.bat", "grade.bat", "verify.bat"):
            path = "DSA_Kit/" + bat
            if path not in names:
                continue
            with archive.open(path) as handle:
                raw = handle.read()
            text = raw.decode("utf-8", "ignore")
            if b"\n" in raw and raw.count(b"\r\n") != raw.count(b"\n"):
                problems.append("%s has bare LF line endings" % bat)
            if ':testruntime' not in text:
                problems.append("%s does not test the bundled runtime" % bat)
            if 'import os, sys' not in text:
                problems.append("%s missing the stdlib self test" % bat)
            if 'catalog' not in text:
                problems.append("%s guard does not test catalog.py" % bat)

        # every module a shipped .py imports must exist in the stdlib zip,
        # otherwise the bundled runtime starts and then dies on an import
        shipped = [name for name in names
                   if name.startswith("DSA_Kit/") and name.count("/") == 1
                   and name.endswith(".py")]
        local = {os.path.basename(name)[:-3] for name in shipped}
        stdlib_zip = "DSA_Kit/runtime/python/python313.zip"
        if stdlib_zip in names:
            with archive.open(stdlib_zip) as handle:
                inner = zipfile.ZipFile(io.BytesIO(handle.read()))
            inner_names = set(inner.namelist())
            needed = set()
            for name in shipped:
                with archive.open(name) as handle:
                    text = handle.read().decode("utf-8", "ignore")
                for line in text.splitlines():
                    match = re.match(r"\s*(?:import|from)\s+([A-Za-z_][\w]*)", line)
                    if match:
                        module = match.group(1)
                        if module not in local and module not in sys.builtin_module_names:
                            needed.add(module)
            for module in sorted(needed):
                if (module + ".pyc") not in inner_names and \
                        (module + "/__init__.pyc") not in inner_names:
                    problems.append("stdlib zip lacks module '%s'" % module)

        cpp = [name for name in names if name.startswith("DSA_Kit/library/cpp/")
               and name.endswith(".cpp")]
        asm = [name for name in names if name.startswith("DSA_Kit/library/asm/")
               and name.endswith(".asm")]
        if len(cpp) < 100:
            problems.append("only %d C++ answers in the zip" % len(cpp))
        if len(asm) < 15:
            problems.append("only %d assembly answers in the zip" % len(asm))

        size = os.path.getsize(target) / (1024.0 * 1024.0)
        print("zip    : %s (%.2f MB, %d files)" % (os.path.basename(target), size, len(names)))
        print("cpp    : %d   asm: %d" % (len(cpp), len(asm)))

    if problems:
        print("")
        for problem in problems:
            print("FAIL  " + problem)
        return 1
    print("")
    print("PACKAGE TEST - every required file present, stdlib intact, launchers guarded")
    return 0


if __name__ == "__main__":
    sys.exit(main())
