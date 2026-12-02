"""Check your own C++ answer against the marker's checklist.

This is the part that replaces "AI review": no model, no internet, no idea that
can be wrong.  It reads the file you wrote (your own code, or the generated
answer), runs the same checks a marker uses, compiles it with the compiler that
is already on the machine, lets GCC's built-in static analyzer look for real
bugs, runs the program, and prints what is still missing - with line numbers.

Usage
    python grade.py                     paste the code, then END on its own line
    python grade.py answer.cpp          check a file
    python grade.py answer.cpp --question "Write a stack class ..."
                                        also check the question's own names

The report is written to output\\check_report.txt as well.
"""

import os
import re
import subprocess
import sys
import tempfile

import toolchain as compiler_finder

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("KIT_OUT_DIR") or os.path.join(BASE_DIR, "output")

PASS, WARN, FAIL, INFO = "PASS", "WARN", "FAIL", "INFO"


COMPILER_HINTS = (
    r"C:\Program Files\CodeBlocks\MinGW\bin\g++.exe",
    r"C:\Program Files (x86)\CodeBlocks\MinGW\bin\g++.exe",
    r"C:\CodeBlocks\MinGW\bin\g++.exe",
    r"C:\Program Files\Dev-Cpp\MinGW64\bin\g++.exe",
    r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin\g++.exe",
    r"C:\Dev-Cpp\MinGW64\bin\g++.exe",
    r"C:\MinGW\bin\g++.exe",
    r"C:\mingw64\bin\g++.exe",
    r"C:\msys64\ucrt64\bin\g++.exe",
    r"C:\msys64\mingw64\bin\g++.exe",
    r"C:\TDM-GCC-64\bin\g++.exe",
    r"C:\Program Files\mingw-w64\bin\g++.exe",
)


_WORKING = {}


def compiler_status(refresh=False):
    """The compiler that actually compiles on this PC, with its reason."""
    if refresh or not _WORKING:
        _WORKING.clear()
        _WORKING.update(compiler_finder.find_working(refresh=refresh))
    return _WORKING


def find_compiler():
    """g++/clang++ that survives a real test compile, or None.

    A file that exists is not a compiler: half-installed MinGW dies inside
    cc1plus.exe with 'libmpc-3.dll was not found'. toolchain.py probes every
    candidate, so grade.bat never trusts a broken one.
    """
    status = compiler_status()
    return status.get("exe") or None


def line_of(code, pattern):
    for number, line in enumerate(code.splitlines(), 1):
        if re.search(pattern, line):
            return number
    return 0


def class_bodies(code):
    """{name: body} for every 'class X { ... };' block in the file."""
    bodies = {}
    pattern = re.compile(r'(?:^|\n)\s*(?:class|struct)\s+(\w+)\s*(?::[^{]*)?\{')
    for match in pattern.finditer(code):
        name = match.group(1)
        depth = 0
        start = match.end() - 1
        for index in range(start, len(code)):
            if code[index] == "{":
                depth += 1
            elif code[index] == "}":
                depth -= 1
                if depth == 0:
                    bodies[name] = (code[start:index + 1], code[:start].count("\n") + 1)
                    break
    return bodies


def compile_code(code, extra=None):
    """(ok, messages, warnings, analyzer_messages)."""
    compiler = find_compiler()
    if not compiler:
        reason = compiler_status().get("message") or "no compiler found (g++ / clang++)"
        return None, [line for line in reason.splitlines() if line.strip()], [], []
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "check.cpp")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(code)
        base = [compiler, "-std=c++11", "-Wall", "-Wextra", "-fsyntax-only"]
        if compiler.endswith("clang++") or compiler.endswith("clang"):
            base = [compiler, "-std=c++11", "-Wall", "-Wextra", "-fsyntax-only"]
        compile_env = compiler_finder.environment(compiler)
        done = subprocess.run(base + [path], capture_output=True, text=True,
                              env=compile_env)
        errors = []
        warnings = []
        for line in (done.stderr or "").splitlines():
            if "error:" in line:
                errors.append(line.replace(path, "your file"))
            elif "warning:" in line:
                warnings.append(line.replace(path, "your file"))
        analyzer = []
        if not errors and extra != "skip-analyzer" and supports_analyzer(compiler):
            done2 = subprocess.run(base + ["-fanalyzer", path], capture_output=True,
                                   text=True, env=compile_env)
            for line in (done2.stderr or "").splitlines():
                if "warning:" in line and "-Wanalyzer" in line:
                    analyzer.append(line.replace(path, "your file"))
        return (not errors), errors, warnings, analyzer


_ANALYZER = {}


def supports_analyzer(compiler):
    """-fanalyzer is GCC only; clang and zig reject it."""
    if compiler not in _ANALYZER:
        with tempfile.TemporaryDirectory() as folder:
            probe = os.path.join(folder, "probe.cpp")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("int main() { return 0; }\n")
            try:
                done = subprocess.run(
                    [compiler, "-fsyntax-only", "-fanalyzer", probe],
                    capture_output=True, text=True, timeout=40,
                    env=compiler_finder.environment(compiler))
                _ANALYZER[compiler] = done.returncode == 0
            except (OSError, subprocess.TimeoutExpired):
                _ANALYZER[compiler] = False
    return _ANALYZER[compiler]


def run_code(code, timeout=6):
    """(ran_ok, output, note). A program waiting on a keypress is not a crash."""
    compiler = find_compiler()
    if not compiler:
        return None, "", "no compiler"
    with tempfile.TemporaryDirectory() as folder:
        source = os.path.join(folder, "run.cpp")
        exe = os.path.join(folder, "run.exe" if os.name == "nt" else "run")
        with open(source, "w", encoding="utf-8") as handle:
            handle.write(code)
        compile_env = compiler_finder.environment(compiler)
        build = None
        for linker in compiler_finder.link_variants(compiler):
            build = subprocess.run([compiler, "-std=c++11"] + linker + ["-o", exe, source],
                                   capture_output=True, text=True, env=compile_env)
            if build.returncode == 0:
                break
        if build is None or build.returncode != 0:
            return False, "", "does not build"
        try:
            done = subprocess.run([exe], capture_output=True, text=True,
                                  timeout=timeout, stdin=subprocess.DEVNULL,
                                  env=compile_env)
            return done.returncode == 0, done.stdout, ""
        except subprocess.TimeoutExpired as expired:
            partial = expired.stdout or ""
            if isinstance(partial, bytes):
                partial = partial.decode("utf-8", "ignore")
            return True, partial, "still running after %ds (a keypress wait)" % timeout


def deep_checks(code, question=None):
    """Every check, as (status, name, hint, line)."""
    findings = []
    add = lambda status, name, hint="", line=0: findings.append(  # noqa: E731
        {"status": status, "item": name, "hint": hint, "line": line})

    bodies = class_bodies(code)
    has_main = re.search(r'\bint\s+main\s*\(', code) is not None

    add(PASS if bodies else FAIL, "a class is declared",
        "" if bodies else "the question asks for a class - wrap the data and the "
                          "operations in one", line_of(code, r'\bclass\b'))
    add(PASS if has_main else FAIL, "main() is present",
        "" if has_main else "without main() nothing runs and the demo points are lost",
        line_of(code, r'\bint\s+main'))

    private_data = re.search(r'\b(private|protected)\s*:', code) is not None
    add(PASS if private_data else WARN, "data members are private",
        "" if private_data else "put the array/index under 'private:' and the methods "
                                "under 'public:' - presentation points",
        line_of(code, r'\b(private|protected)\s*:'))

    constructor = re.search(r'\b(\w+)\s*\(\s*\)\s*(?::[^{]*)?\{', code) is not None
    add(PASS if constructor else WARN, "a constructor initialises the state",
        "" if constructor else "initialise the index/head in the constructor, not in "
                               "main()", line_of(code, r'\b\w+\s*\(\s*\)\s*\{'))

    stl = re.findall(r'std::(vector|list|queue|stack|map|set|deque|array)\b', code)
    add(FAIL if stl else PASS, "no STL containers used",
        "found %s - the question wants the structure written by hand" % ", ".join(sorted(set(stl)))
        if stl else "", line_of(code, r'std::(vector|list|queue|stack|map|set|deque)\b'))

    error_words = [word for word in ("overflow", "underflow", "not found", "empty",
                                     "full") if word in code.lower()]
    add(PASS if len(error_words) >= 2 else WARN, "error cases are reported",
        "" if len(error_words) >= 2 else "print a message for the empty/full/not-found "
                                         "case instead of returning silently",
        line_of(code, r'(?i)(overflow|underflow|not found)'))

    magic = re.findall(r'\[(\d{1,4})\]', code)
    constant = re.search(r'const\s+int\s+\w+\s*=', code) is not None
    add(PASS if (constant or not magic) else WARN, "the size is a named constant",
        "" if (constant or not magic) else "replace the literal %s with const int "
                                           "CAPACITY = ... and use it everywhere"
                                           % (magic[0] if magic else ""),
        line_of(code, r'\[\d{1,4}\]'))

    comments = len(re.findall(r'//', code))
    add(PASS if comments >= 2 else WARN, "the code is commented",
        "" if comments >= 2 else "two short comments (what the index means, why the "
                                 "check is before the write) are easy points",
        line_of(code, r'^\s*//'))

    long_functions = 0
    for name, (body, start) in bodies.items():
        for match in re.finditer(r'\n\s{4}(?:bool|void|int|float|double|long)\s+(\w+)\s*\([^;]*\)\s*\{',
                                 body):
            end = body.find("\n    }", match.end())
            if end == -1:
                continue
            length = body[match.end():end].count("\n")
            if length > 40:
                long_functions += 1
    add(PASS if not long_functions else WARN, "every function fits on a screen",
        "" if not long_functions else "%d function(s) longer than 40 lines - split them"
        % long_functions)

    indent_bad = sum(1 for line in code.splitlines()
                     if line.startswith("  ") and not line.startswith("    ")
                     and not line.startswith("   ") and line.strip())
    add(PASS if indent_bad == 0 else WARN, "indentation is consistent (4 spaces)",
        "" if indent_bad == 0 else "%d line(s) indented by 2 spaces" % indent_bad)

    pause = 'system("pause")' in code
    add(INFO, 'system("pause") at the end',
        "present - Windows will wait for a key" if pause else
        "not present - the console may close before the marker reads the output")

    if question:
        try:
            import spec_builder
            spec = spec_builder.analyse(question)
            if spec["family"] != "none":
                checks = spec_builder.validate(spec, code)
                for name, ok, note in checks:
                    add(PASS if ok else FAIL, name, note)
                add(PASS if re.search(r'\bclass\s+%s\b' % re.escape(spec["class"]), code)
                    else FAIL, "class is named exactly %s" % spec["class"],
                    "" if re.search(r'\bclass\s+%s\b' % re.escape(spec["class"]), code)
                    else "rename it - the marker compares the name with the question")
                if spec["family"] in ("stack", "queue"):
                    want = "CAPACITY = %d" % spec["capacity"]
                    have = re.sub(r"\s+", " ", code)
                    add(PASS if want in have else FAIL,
                        "capacity is %d, as the question says" % spec["capacity"],
                        "" if want in have else "the question's number is %d"
                        % spec["capacity"])
        except Exception as error:  # noqa: BLE001
            add(WARN, "question could not be analysed", str(error))

    return findings


def score(findings):
    """Weighted points out of 10, by category, so the estimate matches a reviewer."""
    weights = {"a class is declared": 1.5, "main() is present": 1.0,
               "data members are private": 0.5, "a constructor initialises the state": 0.5,
               "no STL containers used": 1.5, "error cases are reported": 1.5,
               "the size is a named constant": 0.5, "the code is commented": 0.5,
               "every function fits on a screen": 0.5, "indentation is consistent (4 spaces)": 0.5}
    total = 0.0
    earned = 0.0
    rows = []
    for finding in findings:
        if finding["status"] == INFO:
            continue
        weight = weights.get(finding["item"], 1.0)
        total += weight
        ok = finding["status"] == PASS
        earned += weight if ok else 0.0
        rows.append((finding, weight, ok))
    # compiler + run are worth as much as the whole rule list
    extra = [f for f in findings if f["item"] in ("compiles", "runs", "program prints output",
                                                  "static analyzer finds no bug")]
    return (10.0 * earned / total) if total else 0.0, rows, extra


def evaluate(code, question=None):
    findings = deep_checks(code, question)

    ok, errors, warnings, analyzer = compile_code(code)
    if ok is None:
        findings.insert(0, {"status": INFO, "item": "compiles", "hint": errors[0], "line": 0})
    else:
        findings.insert(0, {"status": PASS if ok else FAIL, "item": "compiles",
                            "hint": "" if ok else (errors[0] if errors else "build failed"),
                            "line": 0})
        if ok:
            findings.insert(1, {"status": PASS if not warnings else WARN,
                                "item": "compiler warnings (-Wall -Wextra)",
                                "hint": "" if not warnings else
                                "%d warning(s): %s" % (len(warnings), warnings[0]),
                                "line": 0})
            findings.insert(2, {"status": PASS if not analyzer else WARN,
                                "item": "static analyzer finds no bug",
                                "hint": "" if not analyzer else analyzer[0], "line": 0})
            ran, output, note = run_code(code)
            findings.insert(3, {"status": PASS if ran else FAIL, "item": "runs",
                                "hint": note if not ran else "", "line": 0})
            findings.insert(4, {"status": PASS if output.strip() else WARN,
                                "item": "program prints output",
                                "hint": "" if output.strip() else "main() prints nothing "
                                                                  "- the marker cannot see "
                                                                  "the result", "line": 0})
    return findings


def report(findings, code, question):
    estimate, rows, _ = score(findings)
    lines = ["=" * 70, "SELF CHECK - your C++ answer against the marker's checklist",
             "=" * 70, ""]
    if question:
        lines += ["Question: " + " ".join(question.split())[:300], ""]
    order = [PASS, WARN, FAIL, INFO]
    for status in order:
        group = [f for f in findings if f["status"] == status]
        if not group:
            continue
        lines.append(status + ":")
        for finding in group:
            where = ("  (line %d)" % finding["line"]) if finding["line"] else ""
            lines.append("  %-28s %s%s" % (finding["item"], finding["hint"], where))
        lines.append("")
    missing = [f for f in findings if f["status"] == FAIL]
    lines.append("-" * 70)
    lines.append("ESTIMATE: %.1f / 10 by these checks" % estimate)
    if missing:
        lines.append("")
        lines.append("TO GET FULL POINTS, FIX THESE %d FIRST:" % len(missing))
        for number, finding in enumerate(missing, 1):
            lines.append("  %d. %s%s" % (number, finding["item"],
                                         ("  -> " + finding["hint"]) if finding["hint"] else ""))
    else:
        lines.append("Nothing failed. Compile it once more on your own machine, then hand it in.")
    lines += ["", "-" * 70,
              "Checks used: class/private/constructor, STL ban, error messages, named "
              "capacity, comments, function length, indentation, g++ -Wall -Wextra, "
              "g++ -fanalyzer (static analysis), and a real run of the program.",
              "=" * 70]
    return "\n".join(lines), estimate


def main():
    args = [item for item in sys.argv[1:] if not item.startswith("--")]
    question = None
    if "--question" in sys.argv:
        index = sys.argv.index("--question")
        if index + 1 < len(sys.argv):
            question = sys.argv[index + 1]
            args = [item for item in args if item != question]

    if args:
        path = args[0]
        with open(path, encoding="utf-8", errors="ignore") as handle:
            code = handle.read()
    else:
        print("Paste your C++ answer, then type END on its own line:")
        collected = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if line.strip().upper() == "END":
                break
            collected.append(line)
        code = "\n".join(collected)

    if not code.strip():
        print("Nothing to check.")
        return 1

    findings = evaluate(code, question)
    text, estimate = report(findings, code, question)
    print(text)
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "check_report.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print("Report saved to: %s" % out_path)
    return 0 if estimate >= 7.0 else 2


if __name__ == "__main__":
    sys.exit(main())
