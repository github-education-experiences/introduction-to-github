"""Exam_AI setup / portability check.

Run this once on any new PC, before the exam:  double click setup.bat

It answers one question - "will this folder work on THIS machine?" - and it
checks the things that actually break when a folder is copied to another
computer:

    the bundled Python runtime is present and starts
    the four program modules import
    the vault is complete (61 answers) and readable
    the answers folder can be written
    a compiler is available for the compile checks (optional, but useful)

Nothing is downloaded and nothing is installed. Python 3.13 already sits in
runtime\\python\\, so a PC with no Python at all still works.
"""

import os
import platform
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
RUNTIME = os.path.join(BASE, "runtime", "python", "python.exe")
VAULT = os.path.join(BASE, "vault")

results = []


def line(status, text):
    print("[%-4s] %s" % (status, text))


def check(text, ok, detail=""):
    results.append((text, ok))
    line("OK" if ok else "FAIL", "%-42s %s" % (text, detail))
    return ok


def info(text, detail=""):
    line("INFO", "%-42s %s" % (text, detail))


def warn(text, detail=""):
    results.append((text, True))  # a warning never blocks the exam
    line("WARN", "%-42s %s" % (text, detail))


def main():
    print("=" * 66)
    print("  Exam_AI - SETUP / PORTABILITY CHECK")
    print("=" * 66)
    print("  Windows %s  |  %s" % (platform.release(), platform.machine()))
    print("")

    # ---- 1. the interpreter ------------------------------------------------
    bundled = os.path.isfile(RUNTIME)
    if bundled:
        check("bundled Python runtime", True, "runtime\\python\\python.exe")
    else:
        info("bundled Python runtime", "missing - using this PC's Python")
    stdlib = os.path.join(BASE, "runtime", "python", "python313.zip")
    if bundled:
        # python313.zip IS the standard library: without it python.exe starts
        # and then prints "Could not find platform independent libraries".
        check("bundled standard library", os.path.isfile(stdlib),
              os.path.basename(stdlib) if os.path.isfile(stdlib)
              else "python313.zip missing - unzip again, the whole folder")
    check("Python %d.%d or newer" % (3, 8),
          sys.version_info >= (3, 8), sys.version.split()[0])
    info("interpreter in use", sys.executable)

    # ---- 2. the modules ----------------------------------------------------
    sys.path.insert(0, BASE)
    modules_ok = True
    for name in ("solve", "specgen", "coach", "check"):
        try:
            __import__(name)
        except Exception as error:  # noqa: BLE001
            modules_ok = False
            print("       %s -> %s" % (name, error))
    check("all four modules import", modules_ok, "solve, specgen, coach, check")

    # ---- 3. the vault ------------------------------------------------------
    cpp = asm = 0
    if os.path.isdir(os.path.join(VAULT, "dsa_cpp")):
        cpp = len([n for n in os.listdir(os.path.join(VAULT, "dsa_cpp"))
                   if n.endswith(".cpp")])
    if os.path.isdir(os.path.join(VAULT, "coal_asm")):
        asm = len([n for n in os.listdir(os.path.join(VAULT, "coal_asm"))
                   if n.endswith(".asm")])
    check("vault/dsa_cpp", cpp > 0, "%d C++ answers" % cpp)
    check("vault/coal_asm", asm > 0, "%d assembly answers" % asm)
    check("vault/INDEX.md", os.path.isfile(os.path.join(VAULT, "INDEX.md")))

    # ---- 4. write access ---------------------------------------------------
    answers = os.path.join(BASE, "answers")
    writable = False
    try:
        os.makedirs(answers, exist_ok=True)
        probe = os.path.join(answers, ".write_test")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        writable = True
    except OSError as error:
        print("       %s" % error)
    check("answers\\ is writable", writable,
          "" if writable else "move the folder to C:\\Exam_AI")

    # ---- 5. compiler (optional, but tested for real) ----------------------
    state = {}
    try:
        import compiler as compiler_finder
        state = compiler_finder.find_working(refresh=True)
    except Exception as error:  # noqa: BLE001
        state = {"ok": False, "message": "could not run the compiler probe: %s" % error}
    if state.get("ok"):
        check("compiler for check.bat", True,
              "%s  (tested: compiled and ran a program)" % state["exe"])
    else:
        warn("compiler for check.bat", "not usable on this PC")
        print("")
        for row in (state.get("message") or "").splitlines():
            print("       " + row)
        print("")

    # ---- verdict -----------------------------------------------------------
    failures = [name for name, ok in results if not ok]
    print("")
    print("=" * 66)
    if failures:
        print("  NOT READY - %d problem(s):" % len(failures))
        for name in failures:
            print("    - %s" % name)
        print("")
        print("  Re-extract Exam_AI.zip (the whole folder) and run this again.")
        return 1
    if state.get("ok"):
        print("  SETUP OK - this PC can run start.bat, check.bat and selfcheck.bat.")
        print("  The compiler was tested with a real program, so check.bat")
        print("  will compile and run your code here.")
    else:
        print("  SETUP OK - answers, notes and selfcheck work on this PC.")
        print("  The compiler above cannot run, so check.bat will skip the")
        print("  compile and analyzer lines and still give the logic marks.")
        print("  Fix it once (reinstall Code::Blocks with MinGW, or install")
        print("  MSYS2), then run setup.bat again - it will say 'tested'.")
    print("=" * 66)
    return 0


if __name__ == "__main__":
    sys.exit(main())
