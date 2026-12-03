"""Acceptance test for the answer folder and the question-specific notes.

Every case runs the real solver in a scratch folder and then checks the two
things that broke before:

    the answer is always written to a file of its own (never only printed)
    a second question never overwrites the first answer
    the notes talk about THIS question (its class, capacity, operations)
    every line number in the notes points at a real line of that answer

Usage:  python tools/output_test.py [--verbose]
Exit code 0 only when every case passes.
"""

import argparse
import contextlib
import io
import os
import re
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "DSA_Kit")
sys.path.insert(0, PKG)

BANNED = [
    "How the points are earned",
    "IF YOU HAVE TO TYPE IT OUT",
    "mistakes that cost points",
    "WHAT TO DELETE / NEVER WRITE",
    "Nothing beyond the standard form was detected",
    "This question is an application or an advanced topic",
]

CASES = [
    ("stack spec", "Write a C++ program for a stack of books, class BookStack of capacity 6, "
                   "push, pop, peek and display.", ".cpp", "BookStack"),
    ("queue spec", "Write a C++ program for a hospital patient queue with class PatientQueue "
                   "of capacity 7, enqueue, dequeue, front and display.", ".cpp", "PatientQueue"),
    ("list spec", "Write a linked list program with class RollList and insertAt, deleteAt "
                  "and display of nodes.", ".cpp", "RollList"),
    ("bst spec", "Write a C++ program to build a binary search tree with class BST, insert, "
                 "search, delete, inorder, preorder and postorder.", ".cpp", "BST"),
    ("avl vault", "Implement an AVL tree with class EmployeeTree for 20 employees, insert, "
                  "delete, search, display and all rotations.", ".cpp", "EmployeeTree"),
    ("heap vault", "Implement a min heap class PriorityQueue of capacity 8 with insert, "
                   "extractMin and display.", ".cpp", "PriorityQueue"),
    ("hash vault", "Write a hash table with linear probing for 50 student roll numbers, "
                   "class RollHash, insert, search and delete.", ".cpp", "RollHash"),
    ("graph vault", "Write a C++ program for Dijkstra shortest path on a graph with cities "
                    "and costs.", ".cpp", None),
    ("two stacks", "Write a C++ program to implement a queue using two stacks.", ".cpp", None),
    ("asm vault", "8086 assembly program using a procedure with a stack frame for recursion.",
     ".asm", None),
    ("theory", "Explain the difference between a stack and a queue in data structures.",
     ".cpp", None),
    ("scenario words", "Lab task: a canteen keeps dirty plates in a pile; the latest plate is "
                       "washed first. Write the C++ program.", ".cpp", None),
]


def run(question, out_dir):
    """Run the solver once, return its console output."""
    old_out = os.environ.get("KIT_OUT_DIR")
    os.environ["KIT_OUT_DIR"] = out_dir
    buffer = io.StringIO()
    old_stdin = sys.stdin
    sys.stdin = io.StringIO(question + "\nEND\n")
    try:
        with contextlib.redirect_stdout(buffer):
            import answer
            answer.OUT_DIR = out_dir
            answer.main()
    finally:
        sys.stdin = old_stdin
        if old_out is None:
            os.environ.pop("KIT_OUT_DIR", None)
        else:
            os.environ["KIT_OUT_DIR"] = old_out
    return buffer.getvalue()


def answers_in(folder):
    return sorted(name for name in os.listdir(folder)
                  if name.lower().endswith((".cpp", ".asm")))


def notes_for(folder, answer_name):
    stem = os.path.splitext(answer_name)[0]
    path = os.path.join(folder, "notes_" + stem + ".txt")
    return path


def check_case(name, question, extension, class_name, verbose=False):
    problems = []
    folder = tempfile.mkdtemp(prefix="exam_answer_")
    try:
        first = run(question, folder)
        files = answers_in(folder)
        if len(files) != 1:
            problems.append("expected 1 answer file, found %d: %s" % (len(files), files))
            return problems, ""
        answer = files[0]
        if not answer.endswith(extension):
            problems.append("wrong extension: %s (wanted %s)" % (answer, extension))
        if extension == ".asm":
            if "Assembly program : " not in first:
                problems.append("console never printed the saved file name")
            if answer not in first:
                problems.append("console named a different file than the one saved")
            with open(os.path.join(folder, answer), encoding="utf-8",
                      errors="ignore") as handle:
                code = handle.read()
            if len(code.splitlines()) < 20:
                problems.append("answer file looks empty (%d lines)" % len(code.splitlines()))
            return problems, code
        if "File : " not in first:
            problems.append("console never printed the saved file name")
        if answer not in first:
            problems.append("console named a different file than the one saved")

        path = os.path.join(folder, answer)
        with open(path, encoding="utf-8", errors="ignore") as handle:
            code = handle.read()
        if len(code.splitlines()) < 20:
            problems.append("answer file looks empty (%d lines)" % len(code.splitlines()))

        notes_path = notes_for(folder, answer)
        if not os.path.isfile(notes_path):
            problems.append("no notes file next to the answer")
            return problems, code
        with open(notes_path, encoding="utf-8") as handle:
            notes = handle.read()

        specific_heads = ("WHAT TO CHANGE IN THIS FILE",
                          "WHAT TO CHANGE IN THIS ASSEMBLY FILE",
                          "THEORY ANSWER NOTES")
        if not any(head in notes for head in specific_heads):
            problems.append("notes are not the question-specific kind")
        for phrase in BANNED:
            if phrase in notes:
                problems.append("generic text came back: %r" % phrase)
        if class_name and extension == ".cpp" and "THEORY ANSWER NOTES" not in notes \
                and class_name not in notes:
            problems.append("notes never mention the class the question asked for (%s)"
                            % class_name)
        if class_name and class_name not in code and "generated" not in notes:
            # the answer must carry the asked class name, or the notes must say
            # exactly how to rename it - one of the two
            if "class name" not in notes.lower() and "CLASS NAME" not in notes:
                problems.append("answer uses another class and notes do not explain the rename")

        # every line number must exist, and every quoted "change line N" text
        # must really be on that line
        lines = code.splitlines()
        for match in re.finditer(r"line (\d+)", notes):
            if int(match.group(1)) > len(lines):
                problems.append("notes point at line %s but the file has %d lines"
                                % (match.group(1), len(lines)))
        for block in re.finditer(r"change line (\d+):  (.+)\n\s+to:  (.+)", notes):
            number = int(block.group(1))
            quoted = block.group(2).strip()
            if number <= len(lines) and quoted not in " ".join(lines[number - 1].split()):
                problems.append("notes quote %r for line %d, but that line is %r"
                                % (quoted, number, lines[number - 1].strip()))

        # the same question twice must land in the same file, not a copy
        second = run(question, folder)
        if answers_in(folder) != files:
            problems.append("running the same question twice created a second file: %s"
                            % answers_in(folder))
        if verbose:
            print("    %-34s -> %s" % (name, answer))
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    return problems, ""


def check_no_overwrite():
    """Two different stack questions must produce two different files."""
    problems = []
    folder = tempfile.mkdtemp(prefix="exam_multi_")
    try:
        run("Write a stack of plates, class PlateStack of capacity 5, push, pop and display.",
            folder)
        run("Write a stack of coins, class CoinStack of capacity 4, push, pop and peek.", folder)
        files = answers_in(folder)
        if len(files) != 2:
            problems.append("two different questions left %d answer files: %s"
                            % (len(files), files))
        notes = [name for name in os.listdir(folder) if name.startswith("notes_")]
        if len(notes) != 2:
            problems.append("expected 2 notes files, found %d: %s" % (len(notes), notes))
        pointer = os.path.join(folder, "_LAST.txt")
        if not os.path.isfile(pointer):
            problems.append("_LAST.txt pointer missing")
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    return problems


def check_empty_input():
    problems = []
    folder = tempfile.mkdtemp(prefix="exam_empty_")
    try:
        text = run("", folder)
        if answers_in(folder):
            problems.append("an empty question still wrote a file")
        if "No question was pasted" not in text:
            problems.append("empty question printed no guidance")
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    return problems


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    failures = 0
    total = 0
    for name, question, extension, class_name in CASES:
        total += 1
        problems, _code = check_case(name, question, extension, class_name, args.verbose)
        if problems:
            failures += 1
            print("FAIL  %s" % name)
            for problem in problems:
                print("        - %s" % problem)
        elif args.verbose:
            print("ok    %s" % name)

    for label, function in (("no overwrite between questions", check_no_overwrite),
                            ("empty input", check_empty_input)):
        total += 1
        problems = function()
        if problems:
            failures += 1
            print("FAIL  %s" % label)
            for problem in problems:
                print("        - %s" % problem)
        elif args.verbose:
            print("ok    %s" % label)

    print("")
    print("ANSWER FOLDER TEST - %d checks, %d failed" % (total, failures))
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
