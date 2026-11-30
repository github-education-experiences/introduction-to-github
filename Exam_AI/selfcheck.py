"""Exam_AI self check.

Verifies that everything needed for the offline exam assistant is in place.
Run selfcheck.bat (or python selfcheck.py) before exam day.
"""

import os
import sqlite3
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENGINE_DIR = os.path.join(BASE_DIR, "engine")
MODEL_PATH = os.path.join(BASE_DIR, "model", "coder.gguf")
VAULT_DIR = os.path.join(BASE_DIR, "vault")
MB = 1024 * 1024

results = []


def check(name, ok, detail=""):
    results.append((ok, name, detail))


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
        fts_ok = True
        fts_detail = "SQLite FTS5 available"
    except Exception as error:  # noqa: BLE001
        fts_ok = False
        fts_detail = str(error)
    check("SQLite FTS5 search", fts_ok, fts_detail)

    cli = os.path.join(ENGINE_DIR, "llama-cli.exe")
    server = os.path.join(ENGINE_DIR, "llama-server.exe")
    dlls = []
    if os.path.isdir(ENGINE_DIR):
        dlls = [f for f in os.listdir(ENGINE_DIR) if f.lower().endswith(".dll")]
    check("engine/llama-cli.exe", os.path.exists(cli),
          "%.1f MB" % (os.path.getsize(cli) / MB) if os.path.exists(cli) else "missing")
    check("engine/llama-server.exe", os.path.exists(server),
          "%.1f MB" % (os.path.getsize(server) / MB) if os.path.exists(server) else "missing")
    check("engine/*.dll runtime libraries", len(dlls) > 0, "%d dll files" % len(dlls))

    model_ok = os.path.exists(MODEL_PATH)
    model_detail = "missing"
    if model_ok:
        size = os.path.getsize(MODEL_PATH)
        model_ok = 65 * MB <= size <= 72 * MB
        model_detail = "%.2f MB" % (size / MB)
    check("model/coder.gguf (65-72 MB)", model_ok, model_detail)

    cpp_files = count_files(os.path.join(VAULT_DIR, "dsa_cpp"), ".cpp")
    asm_files = count_files(os.path.join(VAULT_DIR, "coal_asm"), ".asm")
    check("vault/dsa_cpp (8 C++ files)", cpp_files == 8, "%d files" % cpp_files)
    check("vault/coal_asm (4 assembly files)", asm_files == 4, "%d files" % asm_files)

    keyword_ok = cpp_files == 8 and asm_files == 4
    for sub in ("dsa_cpp", "coal_asm"):
        folder = os.path.join(VAULT_DIR, sub)
        if not os.path.isdir(folder):
            continue
        for name in os.listdir(folder):
            with open(os.path.join(folder, name), "r", encoding="utf-8", errors="ignore") as handle:
                if "KEYWORDS:" not in handle.readline():
                    keyword_ok = False
    check("every vault file starts with KEYWORDS:", keyword_ok, "FTS5 ranking source")

    check("ask.py", os.path.exists(os.path.join(BASE_DIR, "ask.py")))
    check("start.bat", os.path.exists(os.path.join(BASE_DIR, "start.bat")))
    check("webui.bat", os.path.exists(os.path.join(BASE_DIR, "webui.bat")))

    print("=== Exam_AI SELF CHECK ===")
    print("")
    for ok, name, detail in results:
        status = "OK   " if ok else "FAIL "
        print("[%s] %-38s %s" % (status, name, detail))

    failures = [name for ok, name, _ in results if not ok]
    print("")
    if failures:
        print("Result: NOT READY (%d problem(s))" % len(failures))
        if any("engine" in name or "model" in name for name in failures):
            print("Fix: run setup.bat once on a PC with internet, then run this check again.")
        return 1
    print("Result: READY - start.bat works fully offline.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
