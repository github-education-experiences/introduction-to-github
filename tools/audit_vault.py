#!/usr/bin/env python3
"""Audit the Exam_AI vault: syntax-check every C++ file, structure-check every
8086 assembly file, and report a single PASS/FAIL table.

Run from the repository root:  python3 tools/audit_vault.py
"""

import os
import re
import subprocess
import sys

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Exam_AI")
VAULT = os.path.join(ROOT, "vault")


def check_cpp(path):
    result = subprocess.run(
        ["g++", "-std=c++11", "-Wall", "-Wextra", "-fsyntax-only", path],
        capture_output=True,
        text=True,
    )
    problems = []
    if result.returncode != 0:
        problems.append("compile error:\n" + result.stderr.strip()[:600])
    text = open(path, encoding="utf-8", errors="replace").read()
    if "<iostream>" not in text:
        problems.append("missing <iostream>")
    if "int main" not in text:
        problems.append("missing main")
    if "nullptr" in text:
        problems.append("uses nullptr (course style wants NULL)")
    if "std::vector" in text or "std::map" in text or "<vector>" in text or "<algorithm>" in text:
        problems.append("uses STL container/algorithm")
    if "system(\"pause\")" not in text:
        problems.append("missing system(\"pause\")")
    return problems, result.stderr.strip()


def strip_comments(text):
    lines = []
    for line in text.splitlines():
        if ";" in line:
            line = line.split(";", 1)[0]
        lines.append(line)
    return "\n".join(lines)


def check_asm(path):
    raw = open(path, encoding="utf-8", errors="replace").read()
    text = strip_comments(raw)
    problems = []
    model_small = ".model small" in text.lower()
    if not model_small and "org 100h" not in text.lower():
        problems.append("neither ORG 100h nor .model small")
    if model_small:
        for segment in (".stack", ".data", ".code"):
            if segment not in text.lower():
                problems.append("missing %s segment" % segment)
        if "end main" not in text.lower():
            problems.append("missing 'end main'")
        if "4ch" not in text.lower() and "4c00h" not in text.lower():
            problems.append("missing DOS exit")
        procs = re.findall(r"^\s*(\w+)\s+proc\b", text, re.I | re.M)
        endps = re.findall(r"^\s*(\w+)\s+endp\b", text, re.I | re.M)
    else:
        if "section .text" not in text.lower():
            problems.append("missing section .text")
        if "4c00h" not in text.lower():
            problems.append("missing mov ax,4C00h exit")
        procs = [name for name in re.findall(r"^(\w+):", text, re.M)
                 if name.lower() not in ("start", "main")]
        endps = []
        for name in procs:
            body = re.search(r"^%s:\s*$(.*?)^\s*ret\s*$" % re.escape(name), text, re.M | re.S)
            if not body:
                problems.append("procedure %s has no ret" % name)
    if model_small:
        if sorted(p.lower() for p in procs) != sorted(e.lower() for e in endps):
            problems.append("proc/endp mismatch %s vs %s" % (procs, endps))

    labels_defined = set(l.lower() for l in re.findall(r"^([A-Za-z_.][\w.]*):", text, re.M))
    jump_targets = set(
        t.lower()
        for t in re.findall(r"\b(?:jmp|je|jne|jz|jnz|jb|ja|jbe|jae|jl|jg|jle|jge|jc|jnc|loop)\s+([A-Za-z_.][\w.]*)", text, re.I)
    )
    for target in jump_targets:
        if re.fullmatch(r"[\w.]+", target) and target not in labels_defined:
            problems.append("undefined jump target %s" % target)
    if "int 21h" not in text.lower():
        problems.append("no DOS interrupt 21h")
    return problems, ""


def main():
    failures = 0
    counts = {"cpp": 0, "asm": 0}
    for folder, kind in (("dsa_cpp", "cpp"), ("coal_asm", "asm")):
        directory = os.path.join(VAULT, folder)
        if not os.path.isdir(directory):
            print("missing folder", directory)
            failures += 1
            continue
        for name in sorted(os.listdir(directory)):
            path = os.path.join(directory, name)
            if kind == "cpp" and name.endswith(".cpp"):
                problems, notes = check_cpp(path)
            elif kind == "asm" and name.endswith(".asm"):
                problems, notes = check_asm(path)
            else:
                continue
            counts[kind] += 1
            status = "PASS" if not problems else "FAIL"
            print("%-40s %s" % (name, status))
            if problems:
                failures += 1
                for problem in problems:
                    print("    -", problem)
    print()
    print("C++ files : %d" % counts["cpp"])
    print("ASM files : %d" % counts["asm"])
    print("Failures  : %d" % failures)
    print("Result    : %s" % ("ALL PASS" if failures == 0 else "NEEDS WORK"))
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
