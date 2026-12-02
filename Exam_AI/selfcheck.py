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
    check("coach.py (exam notes writer)",
          os.path.exists(os.path.join(BASE_DIR, "coach.py")))

    try:
        sys.path.insert(0, BASE_DIR)
        import coach  # noqa: E402
        import specgen  # noqa: E402
        probe_question = ("Write a C++ program with class Stack using a fixed size array "
                          "of 5 elements, top = -1, with push, pop, peek, isEmpty, isFull "
                          "and display, printing overflow and underflow messages.")
        probe_spec = specgen.analyse(probe_question)
        probe_code = specgen.build(probe_spec)
        probe_checks = specgen.validate(probe_spec, probe_code)
        probe_notes = coach.build_notes(probe_question, probe_spec, probe_checks,
                                        probe_code, "probe.cpp")
        notes_ok = all(part in probe_notes for part in (
            "HOW THE MARKS ARE EARNED", "IF THE QUESTION CHANGES", "WHAT TO DELETE",
            "SPOKEN ANSWER", "line "))
        check("exam notes can be written from a question", notes_ok,
              "%d characters" % len(probe_notes))
    except Exception as error:  # noqa: BLE001
        check("exam notes can be written from a question", False, str(error))

    try:
        sys.path.insert(0, BASE_DIR)
        import check as checker  # noqa: E402
        good = """const int CAPACITY = 5;\n// array stack\nclass Stack {\nprivate:\n    int data[CAPACITY];\n    int top;\npublic:\n    Stack() {\n        top = -1;\n    }\n    bool isEmpty() const {\n        return top == -1;\n    }\n    void push(int value) {\n        if (top == CAPACITY - 1) {\n            std::cout << "Stack Overflow" << std::endl;\n            return;\n        }\n        data[++top] = value;\n    }\n    int pop() {\n        if (isEmpty()) {\n            std::cout << "Stack Underflow" << std::endl;\n            return -1;\n        }\n        return data[top--];\n    }\n};\nint main() {\n    Stack s;\n    s.push(1);\n    std::cout << s.pop() << std::endl;\n    return 0;\n}\n"""
        bad = "#include <stack>\nint main() { std::stack<int> s; s.push(1); return 0; }\n"
        good_score, _, _ = checker.score(checker.evaluate(good))
        bad_score, _, _ = checker.score(checker.evaluate(bad))
        check("check.py grades a good answer higher than a bad one",
              good_score > bad_score + 3,
              "good %.1f vs bad %.1f" % (good_score, bad_score))
    except Exception as error:  # noqa: BLE001
        check("check.py grades a good answer higher than a bad one", False, str(error))

    model_files = []
    model_dir = os.path.join(BASE_DIR, "model")
    if os.path.isdir(model_dir):
        model_files = [n for n in os.listdir(model_dir) if n.lower().endswith(".gguf")]
    check("optional model present", bool(model_files),
          ", ".join(model_files) if model_files else "not bundled - notes still work",
          optional=True)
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

    engine = None
    for name in ("llama-cli.exe", "llama-app.exe", "llama.exe", "llama-cli", "llama-app"):
        path = os.path.join(BASE_DIR, "engine", name)
        if os.path.exists(path):
            engine = path
            break
    check("optional AI engine", True,
          os.path.basename(engine) if engine
          else "not installed - setup.bat adds it, notes still work",
          optional=True)
    check("optional AI model", bool(model_files),
          ", ".join(model_files) if model_files else "not bundled",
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
