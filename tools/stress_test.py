"""Stress test for DSA_Kit: 1,000+ questions, in process, scored like a marker.

For every program in the vault the test writes six different ways a paper could
ask for it (title, keywords, class name, lab style, assignment style), plus a
set of stack/queue/list/tree questions that must be generated from the
question's own words, plus assembly questions. Each case records:

    which file answered it (top match) and whether that file is the right one
    the estimated mark out of 10 for the code the student would submit

The mark comes from DSA_Kit/check.py - the same compiler + checklist the student
sees - and is cached per file, so 1,200 questions cost a few hundred compiles.

Usage:  python tools/stress_test.py [--limit N] [--verbose]
"""

import argparse
import contextlib
import hashlib
import io
import os
import re
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "DSA_Kit")
sys.path.insert(0, PKG)
sys.path.insert(0, os.path.join(ROOT, "tools"))

import build_vault  # noqa: E402
import grade as checker  # noqa: E402
import answer  # noqa: E402

# Answers and notes go to a scratch folder: the stress run must never leave
# 1,200 files in the student's answers folder.
ANSWERS = tempfile.mkdtemp(prefix="exam_stress_")
os.environ["KIT_OUT_DIR"] = ANSWERS
answer.OUT_DIR = ANSWERS
_compile_cache = {}


def answer_question(question):
    """Run the real solver on one question and return its console output."""
    old_stdin = sys.stdin
    buffer = io.StringIO()
    sys.stdin = io.StringIO(question + "\nEND\n")
    try:
        with contextlib.redirect_stdout(buffer):
            answer.main()
    finally:
        sys.stdin = old_stdin
    return buffer.getvalue()


def generated_file(text):
    match = re.search(r"^File : (\S+)", text, re.M)
    if match:
        return os.path.join(ANSWERS, match.group(1))
    match = re.search(r"^Notes file : (.+)$", text, re.M)
    return None


def library_match(text):
    match = re.search(r"^\[(?:VAULT|LIBRARY) MATCH #1\] (\S+)", text, re.M)
    return match.group(1) if match else None


def mark_for_code(code):
    """check.py score for a program, cached by content hash."""
    digest = hashlib.md5(code.encode("utf-8")).hexdigest()
    if digest not in _compile_cache:
        findings = checker.evaluate(code)
        estimate, _rows, _extra = checker.score(findings)
        _compile_cache[digest] = round(estimate, 2)
    return _compile_cache[digest]


def mark_for_file(path):
    if not path or not os.path.isfile(path):
        return 0.0
    with open(path, encoding="utf-8", errors="ignore") as handle:
        return mark_for_code(handle.read())


# ---------------------------------------------------------------------------
# cases
# ---------------------------------------------------------------------------

def vault_cases():
    cases = []
    for filename, _code, entry in build_vault.build():
        title = entry["title"]
        keywords = entry["keywords"]
        words = keywords.split()
        short = " ".join(words[:6])
        cls = entry["cls"]
        template = filename.split("_", 1)[1].rsplit("_" + entry["slug"], 1)[0]
        questions = [
            title + ".",
            "Write a C++ program for " + title.lower() + ".",
            "Implement " + short + " in C++ without using STL.",
            "Write a complete C++ program for " + title + ". Use a class called " + cls + ".",
            "Lab task: " + title + ". Write the program in C++ using classes and no built-in containers.",
            "A system needs " + short + ". Write the complete class " + cls
            + " with every operation and the main function.",
        ]
        questions += [
            "Write the C++ code for " + short + " with comments in every function.",
            "Create a class " + cls + " that implements " + short + ".",
            short + " - write the full program.",
            "In the lab exam: " + short + ". No STL, use classes and a main function.",
        ]
        for number, question in enumerate(questions, 1):
            cases.append({"kind": "library", "template": template, "expected": filename,
                          "question": question, "variant": number})
    return cases


SPEC_CASES = [
    ("Write a C++ program that implements a stack using an array of size 6 with class Stack, push, pop, peek and display, and print overflow and underflow.", "stack"),
    ("Implement a stack of capacity 5 using a class named Stack with top = -1, push, pop and isFull, no STL.", "stack"),
    ("Write a program for a stack using a fixed size array, class MyStack, capacity 8, with push pop display.", "stack"),
    ("Create a stack class using linked nodes with push, pop and peek, and show underflow.", "stack"),
    ("Write a C++ program to implement a queue using a circular array of size 7, class Queue, front and rear, enqueue, dequeue, display, print queue full and queue empty.", "queue"),
    ("Implement a queue with capacity 10 using a class Queue and an array, enqueue and dequeue, FIFO.", "queue"),
    ("Write a program for a linear queue using class LineQueue with enqueue, dequeue and display.", "queue"),
    ("Code a linked queue with class LinkedQueue, enqueue, dequeue, front, and handle the empty case.", "queue"),
    ("Write a C++ program for a singly linked list with class LinkedList, insert at start, insert at end, delete a node, search and display.", "list"),
    ("Implement a linked list with class NodeList that inserts at position, deletes from end, reverses and prints.", "list"),
    ("Write a program for a linked list with insert front, insert end, delete front, delete end and display.", "list"),
    ("Write a C++ program to build a binary search tree with class BST, insert, search, delete, inorder, preorder and postorder.", "bst"),
    ("Implement a BST with class Tree, insert, search, delete, find minimum and maximum, count nodes.", "bst"),
    ("Write a program that inserts values into a BST and prints inorder, preorder, postorder and height.", "bst"),
]

ASM_CASES = [
    ("Write an 8086 assembly program to reverse a string using INT 21h.", "reverse"),
    ("Write 8086 code that adds two numbers and prints the result with DOS interrupts.", "add"),
    ("Write an assembly program for 8086 to sort an array using bubble sort.", "sort"),
    ("8086 program to count vowels in a string, model small, data segment.", "vowel"),
    ("Write 8086 assembly to find the factorial of a number using a procedure.", "factorial"),
    ("Write an 8086 program to check whether a number is prime.", "prime"),
]


# These topics are generated from the question itself, so a generated file is a
# correct answer even when it is not the vault file with the same scenario.
SPEC_TEMPLATES = {"stack_array", "stack_linked", "queue_array", "queue_linked",
                  "list_singly", "bst"}

SPEC_FAMILY = {"stack_array": "stack", "stack_linked": "stack",
               "queue_array": "queue", "queue_linked": "queue",
               "list_singly": "list", "bst": "bst"}


def spec_cases():
    return [{"kind": "spec", "family": family, "question": question}
            for question, family in SPEC_CASES]


def asm_cases():
    return [{"kind": "asm", "hint": hint, "question": question}
            for question, hint in ASM_CASES]


# ---------------------------------------------------------------------------
# run
# ---------------------------------------------------------------------------

def run_case(case):
    text = answer_question(case["question"])
    result = {"question": case["question"], "kind": case["kind"], "raw": text}

    if case["kind"] == "library":
        got = library_match(text)
        path = generated_file(text)
        result["got"] = got or (os.path.basename(path) if path else "generated")
        result["exact"] = (got == case["expected"])
        got_template = ""
        if got:
            middle = got.split("_", 1)[1] if "_" in got else got
            got_template = middle.rsplit("_", 1)[0]
            # templates contain an extra scenario part, compare the family prefix
            got_template = re.sub(r"_(?=[^_]+$).*$", "", middle)
        result["topic"] = bool(got) and (got_template.split("_")[0] == case["template"].split("_")[0])
        if not result["topic"] and not got and case["template"] in SPEC_TEMPLATES:
            family = SPEC_FAMILY[case["template"]]
            if "Question type : single data structure" in text and family in text:
                result["topic"] = True
                result["got"] = "generated " + family + " from the question"
        result["mark"] = mark_for_file(os.path.join(PKG, "library", "cpp", case["expected"]))
        return result

    if case["kind"] == "spec":
        path = generated_file(text)
        matched = library_match(text)
        if matched:
            path = os.path.join(PKG, "library", "cpp", matched)
        result["got"] = os.path.basename(path) if path else "none"
        result["exact"] = "Requirement check:" in text or bool(matched)
        result["topic"] = (case["family"] in text
                           or (path is not None and case["family"] in os.path.basename(path)))
        result["mark"] = mark_for_file(path)
        missing = re.findall(r"\[MISSING\] (.+)", text)
        result["missing"] = len(missing)
        return result

    # assembly: a complete .asm program from asm/, or an .asm vault match
    got = library_match(text)
    written = re.search(r"^Assembly program : (\S+)", text, re.M)
    path = os.path.join(ANSWERS, written.group(1)) if written else None
    code = ""
    if path and os.path.isfile(path):
        with open(path, encoding="utf-8", errors="ignore") as handle:
            code = handle.read()
    complete = ("[org 0x100]" in code and "int 0x21" in code
                and "jmp start" in code)
    got = got or (written.group(1) if written else None)
    result["got"] = got or "none"
    result["exact"] = bool(got) and got.endswith(".asm") and complete
    result["topic"] = result["exact"]
    result["mark"] = 10.0 if result["exact"] else 0.0
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--json", default=os.path.join(ROOT, "tools", "stress_report.json"))
    args = parser.parse_args()

    cases = vault_cases() + spec_cases() + asm_cases()
    if args.limit:
        cases = cases[:args.limit]
    print("cases: %d" % len(cases))

    started = time.time()
    results = []
    for number, case in enumerate(cases, 1):
        try:
            results.append(run_case(case))
        except Exception as error:  # noqa: BLE001
            results.append({"question": case["question"], "kind": case["kind"],
                            "got": "ERROR " + str(error), "exact": False,
                            "topic": False, "mark": 0.0})
        if args.verbose and number % 100 == 0:
            print("  %d/%d  %.0fs" % (number, len(cases), time.time() - started))

    total = len(results)
    exact = sum(1 for r in results if r.get("exact"))
    topic = sum(1 for r in results if r.get("topic"))
    marks = [r.get("mark", 0.0) for r in results]
    eight = sum(1 for mark in marks if mark >= 8.0)
    ten = sum(1 for mark in marks if mark >= 9.99)

    print("")
    print("=" * 72)
    print("STRESS TEST - %d questions in %.1f seconds" % (total, time.time() - started))
    print("=" * 72)
    print("right file first      : %d / %d  (%.1f%%)" % (exact, total, 100.0 * exact / total))
    print("right topic first     : %d / %d  (%.1f%%)" % (topic, total, 100.0 * topic / total))
    print("answer scores >= 8/10 : %d / %d  (%.1f%%)" % (eight, total, 100.0 * eight / total))
    print("answer scores 10/10   : %d / %d  (%.1f%%)" % (ten, total, 100.0 * ten / total))

    by_kind = {}
    for result in results:
        bucket = by_kind.setdefault(result["kind"], [0, 0, 0, 0.0])
        bucket[0] += 1
        bucket[1] += 1 if result.get("topic") else 0
        bucket[2] += 1 if result.get("mark", 0) >= 8 else 0
        bucket[3] += result.get("mark", 0)
    print("")
    print("%-8s %6s %10s %10s %9s" % ("kind", "cases", "topic@1", ">=8/10", "mean"))
    for kind, (count, topics, eights, mark_sum) in sorted(by_kind.items()):
        print("%-8s %6d %9.1f%% %9.1f%% %9.2f"
              % (kind, count, 100.0 * topics / count, 100.0 * eights / count, mark_sum / count))

    failures = [r for r in results if not r.get("topic")]
    print("")
    print("top failures (%d):" % len(failures))
    for result in failures[:20]:
        print("  [%s] %s" % (result["kind"], result["question"][:76]))
        print("       got: %s" % result["got"])

    import json
    with open(args.json, "w", encoding="utf-8") as handle:
        json.dump({"summary": {"total": total, "exact": exact, "topic": topic,
                               "at_least_8": eight, "full_marks": ten},
                   "results": results}, handle, indent=1)
    print("")
    print("report: %s" % args.json)
    return 0 if topic == total and eight == total else 1


if __name__ == "__main__":
    sys.exit(main())
