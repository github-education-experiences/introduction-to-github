"""Exam_AI self check.

The package no longer needs an AI engine or model: solve.py answers questions
with real algorithms and the verified vault. The engine/model are optional
extras for ask.py (start_ai.bat).

Run selfcheck.bat before exam day.
"""

import os
import sqlite3
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VAULT_DIR = os.path.join(BASE_DIR, "vault")
MODEL_PATH = os.path.join(BASE_DIR, "model", "coder.gguf")
MB = 1024 * 1024

results = []


def check(name, ok, detail="", optional=False):
    results.append((ok, name, detail, optional))


def count_files(folder, extension):
    if not os.path.isdir(folder):
        return 0
    return len([f for f in os.listdir(folder) if f.endswith(extension)])


def main():
    check("Python 3.8 or newer", sys.version_info >= (3, 8),
          "%d.%d.%d" % sys.version_info[:3])

    try:
        conn = sqlite3.connect(":memory:")
        conn.execute("CREATE VIRTUAL TABLE probe USING fts5(a)")
        conn.close()
        check("SQLite FTS5 search", True, "available")
    except Exception as error:  # noqa: BLE001
        check("SQLite FTS5 search", False, str(error))

    check("vault/INDEX.md (question map)", os.path.exists(os.path.join(VAULT_DIR, "INDEX.md")))
    check("solve.py (main solver)", os.path.exists(os.path.join(BASE_DIR, "solve.py")))
    check("specgen.py (scope-limited generator)",
          os.path.exists(os.path.join(BASE_DIR, "specgen.py")))
    check("start.bat", os.path.exists(os.path.join(BASE_DIR, "start.bat")))
    check("vault_only.bat", os.path.exists(os.path.join(BASE_DIR, "vault_only.bat")))

    cpp_files = count_files(os.path.join(VAULT_DIR, "dsa_cpp"), ".cpp")
    asm_files = count_files(os.path.join(VAULT_DIR, "coal_asm"), ".asm")
    check("vault/dsa_cpp (41 C++ answers)", cpp_files >= 41, "%d files" % cpp_files)
    check("vault/coal_asm (20 assembly answers)", asm_files >= 20, "%d files" % asm_files)

    keyword_ok = True
    for sub in ("dsa_cpp", "coal_asm"):
        folder = os.path.join(VAULT_DIR, sub)
        if not os.path.isdir(folder):
            continue
        for name in os.listdir(folder):
            with open(os.path.join(folder, name), "r", encoding="utf-8",
                      errors="ignore") as handle:
                if "KEYWORDS:" not in handle.readline():
                    keyword_ok = False
    check("every vault file starts with KEYWORDS:", keyword_ok, "search source")

    answers_dir = os.path.join(BASE_DIR, "answers")
    try:
        os.makedirs(answers_dir, exist_ok=True)
        probe = os.path.join(answers_dir, ".write_test")
        with open(probe, "w") as handle:
            handle.write("x")
        os.remove(probe)
        writable = True
        detail = "writable"
    except OSError as error:
        writable = False
        detail = str(error)
    check("answers/ folder writable", writable, detail)

    engine = os.path.join(BASE_DIR, "engine", "llama-cli.exe")
    model_size = os.path.getsize(MODEL_PATH) if os.path.exists(MODEL_PATH) else 0
    check("optional AI engine", True,
          "installed" if os.path.exists(engine) else "not installed (not needed for start.bat)",
          optional=True)
    check("optional AI model", True,
          "%.1f MB" % (model_size / MB) if model_size else "not installed (not needed for start.bat)",
          optional=True)

    print("=== Exam_AI SELF CHECK ===")
    print("")
    for ok, name, detail, optional in results:
        if optional:
            status = "INFO "
        else:
            status = "OK   " if ok else "FAIL "
        print("[%s] %-34s %s" % (status, name, detail))

    failures = [name for ok, name, _d, optional in results
                if not ok and not optional]
    print("")
    if failures:
        print("Result: NOT READY (%d problem(s))" % len(failures))
        return 1
    print("Result: READY - start.bat answers questions offline, no AI needed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
