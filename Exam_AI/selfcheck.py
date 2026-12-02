"""Exam_AI self check.

Run selfcheck.bat before exam day. Everything here must say READY: the solver,
the notes writer, the answer checker and the vault are all that the package
needs - there is no AI engine and no model to install.
"""

import os
import sqlite3
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VAULT_DIR = os.path.join(BASE_DIR, "vault")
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
    check("templates.py (keyword -> template)",
          os.path.exists(os.path.join(BASE_DIR, "templates.py")))

    programs_dir = os.path.join(BASE_DIR, "programs")
    program_files = count_files(programs_dir, ".cpp")
    check("programs/ (complete templates, keywords)", program_files >= 29,
          "%d programs" % program_files)
    scenario_files = count_files(os.path.join(programs_dir, "scenarios"), ".cpp")
    check("programs/scenarios (worked examples)", scenario_files >= 7,
          "%d scenarios" % scenario_files)
    if program_files:
        try:
            import templates                                    # noqa: F401
            probe = templates.detect("heap")
            expected = "12_heap.cpp"
            got = probe["topic"]["file"] if probe else "none"
            check("keyword 'heap' -> the heap program", got == expected, got)
        except Exception as error:                              # noqa: BLE001
            check("keyword 'heap' -> the heap program", False, str(error))

    stdlib = os.path.join(BASE_DIR, "runtime", "python", "python313.zip")
    if os.path.isdir(os.path.join(BASE_DIR, "runtime", "python")):
        check("bundled standard library (python313.zip)", os.path.isfile(stdlib),
              "present" if os.path.isfile(stdlib)
              else "MISSING - unzip Exam_AI.zip again, do not copy the folder")

    try:
        sys.path.insert(0, BASE_DIR)
        import diffnotes  # noqa: E402
        import specgen  # noqa: E402
        probe_question = ("Write a C++ program with class Stack using a fixed size array "
                          "of 5 elements, top = -1, with push, pop, peek, isEmpty, isFull "
                          "and display, printing overflow and underflow messages.")
        probe_spec = specgen.analyse(probe_question)
        probe_code = specgen.build(probe_spec)
        probe_notes = diffnotes.build_notes(probe_question, probe_code, "probe.cpp")
        notes_ok = all(part in probe_notes for part in (
            "WHAT TO CHANGE IN THIS FILE", "line ", "SAY THIS IF THE TEACHER ASKS"))
        notes_ok = notes_ok and "HOW THE MARKS ARE EARNED" not in probe_notes
        check("question-specific notes can be written", notes_ok,
              "%d characters" % len(probe_notes))
    except Exception as error:  # noqa: BLE001
        check("question-specific notes can be written", False, str(error))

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

    check("start.bat", os.path.exists(os.path.join(BASE_DIR, "start.bat")))
    check("check.bat (grade your own code)",
          os.path.exists(os.path.join(BASE_DIR, "check.bat")))
    check("no AI engine / model required",
          not os.path.isdir(os.path.join(BASE_DIR, "model")), "clean package")

    cpp_files = count_files(os.path.join(VAULT_DIR, "dsa_cpp"), ".cpp")
    asm_files = count_files(os.path.join(VAULT_DIR, "coal_asm"), ".asm")
    check("vault/dsa_cpp (C++ answers)", cpp_files >= 100, "%d files" % cpp_files)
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
    print("Result: READY - start.bat answers questions offline.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
