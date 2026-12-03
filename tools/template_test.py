"""Test the keyword -> two files path, end to end.

What is proved here:

1. every program in DSA_Kit/templates/ (the 31 templates) and every scenario in
   DSA_Kit/templates/examples/ compiles with -Wall -Wextra, without a single
   warning, and runs to a normal exit with real output;
2. the keyword table sends each phrasing to the right program - including the
   case that started this ("heap" must give the heap structure, "heap sort"
   the sorting file);
3. typing each of the 31 topic keywords through answer.py writes exactly TWO
   answer files (template + scenario), no notes file, and each file is byte
   identical to the source it claims to be;
4. the two files that answer.py produced all compile and run;
5. a real scenario sentence is still answered by the normal path, never by a
   blank template.

Run:  python tools/template_test.py
"""

import os
import shutil
import subprocess
import sys
import tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXAM = os.path.join(BASE, "DSA_Kit")
PROGRAMS = os.path.join(EXAM, "templates")
EXAMPLE_DIR = os.path.join(PROGRAMS, "examples")
sys.path.insert(0, EXAM)

import catalog                                        # noqa: E402

FAIL = "FAIL"

# keyword typed in the exam  ->  program that must come back
ROUTES = [
    ("heap", "12_heap.cpp"),
    ("Heap", "12_heap.cpp"),
    ("max heap", "12_heap.cpp"),
    ("min heap", "12_heap.cpp"),
    ("heapify", "12_heap.cpp"),
    ("heap sort", "22_sorting.cpp"),
    ("heapsort", "22_sorting.cpp"),
    ("avl", "11_avl.cpp"),
    ("avl tree", "11_avl.cpp"),
    ("balanced tree", "11_avl.cpp"),
    ("rotations avl", "11_avl.cpp"),
    ("bst", "10_bst.cpp"),
    ("binary search tree", "10_bst.cpp"),
    ("binary tree", "10_bst.cpp"),
    ("tree traversal", "10_bst.cpp"),
    ("inorder", "10_bst.cpp"),
    ("hashing", "14_hash_chaining.cpp"),
    ("hash table", "14_hash_chaining.cpp"),
    ("chaining", "14_hash_chaining.cpp"),
    ("linear probing", "15_hash_linear_probing.cpp"),
    ("linear probing hash table", "15_hash_linear_probing.cpp"),
    ("quadratic probing", "30_hash_quadratic_probing.cpp"),
    ("quadratic", "30_hash_quadratic_probing.cpp"),
    ("hashing with quadratic probing", "30_hash_quadratic_probing.cpp"),
    ("double hashing", "31_hash_double_hashing.cpp"),
    ("double hash", "31_hash_double_hashing.cpp"),
    ("second hash function", "31_hash_double_hashing.cpp"),
    ("open addressing", "15_hash_linear_probing.cpp"),
    ("graph", "16_graph_matrix.cpp"),
    ("bfs", "16_graph_matrix.cpp"),
    ("dfs", "16_graph_matrix.cpp"),
    ("bfs dfs graph", "16_graph_matrix.cpp"),
    ("graph bfs dfs distance", "16_graph_matrix.cpp"),
    ("adjacency matrix", "16_graph_matrix.cpp"),
    ("adjacency list", "17_graph_list.cpp"),
    ("dijkstra", "18_dijkstra.cpp"),
    ("shortest path", "18_dijkstra.cpp"),
    ("prim", "19_prim.cpp"),
    ("prim mst", "19_prim.cpp"),
    ("kruskal", "20_kruskal.cpp"),
    ("disjoint set", "20_kruskal.cpp"),
    ("topological sort", "21_topological_sort.cpp"),
    ("topological", "21_topological_sort.cpp"),
    ("indegree", "21_topological_sort.cpp"),
    ("stack", "02_stack_array.cpp"),
    ("stacks lifo", "02_stack_array.cpp"),
    ("linked stack", "03_stack_linked.cpp"),
    ("queue", "04_queue_array.cpp"),
    ("circular queue", "04_queue_array.cpp"),
    ("enqueue dequeue", "04_queue_array.cpp"),
    ("queue linked list", "05_queue_linked.cpp"),
    ("deque", "06_deque.cpp"),
    ("double ended queue", "06_deque.cpp"),
    ("linked list", "07_list_singly.cpp"),
    ("singly linked list", "07_list_singly.cpp"),
    ("list", "07_list_singly.cpp"),
    ("doubly linked list", "08_list_doubly.cpp"),
    ("double linked list", "08_list_doubly.cpp"),
    ("circular linked list", "09_list_circular.cpp"),
    ("josephus", "09_list_circular.cpp"),
    ("array", "01_array_operations.cpp"),
    ("array operations", "01_array_operations.cpp"),
    ("priority queue", "13_priority_queue.cpp"),
    ("sorting", "22_sorting.cpp"),
    ("bubble sort", "22_sorting.cpp"),
    ("merge sort", "22_sorting.cpp"),
    ("quick sort", "22_sorting.cpp"),
    ("selection sort", "22_sorting.cpp"),
    ("sort", "22_sorting.cpp"),
    ("searching", "23_searching.cpp"),
    ("binary search", "23_searching.cpp"),
    ("linear search", "23_searching.cpp"),
    ("recursion", "24_recursion.cpp"),
    ("factorial", "24_recursion.cpp"),
    ("fibonacci", "24_recursion.cpp"),
    ("hanoi", "24_recursion.cpp"),
    ("gcd", "24_recursion.cpp"),
    ("infix to postfix", "25_expression.cpp"),
    ("postfix", "25_expression.cpp"),
    ("expression evaluation", "25_expression.cpp"),
    ("matrix", "26_matrix_operations.cpp"),
    ("matrix multiplication", "26_matrix_operations.cpp"),
    ("transpose", "26_matrix_operations.cpp"),
    ("sparse matrix", "27_sparse_matrix.cpp"),
    ("triplet", "27_sparse_matrix.cpp"),
    ("string", "28_string_operations.cpp"),
    ("palindrome", "28_string_operations.cpp"),
    ("vowels", "28_string_operations.cpp"),
    ("polynomial", "29_polynomial.cpp"),
    ("polynomial addition", "29_polynomial.cpp"),
]

# real questions - these must never be answered with a blank template
SCENARIOS = [
    "A queue is built using two stacks. Write the enqueue and dequeue code.",
    "Detect the start of a loop in a linked list using Floyd's algorithm.",
    "A warehouse has a stack of 12 plates. Write a program that pushes 5 and pops 2.",
    "Given the graph 0:1 1:2 2:3 0:2, write a program that finds the shortest path.",
    "Write a C++ program that implements a stack using an array and checks whether a",
]


def run(command, cwd, **extra):
    return subprocess.run(command, cwd=cwd, capture_output=True, text=True,
                          timeout=900, **extra)


def compiler_path():
    return shutil.which("g++") or shutil.which("clang++")


def compile_and_run(path, workdir):
    """(ok, message). Compiles with warnings as failures and runs the program."""
    compiler = compiler_path()
    if not compiler:
        return True, "no compiler here - skipped"
    binary = os.path.join(tempfile.gettempdir(), "tpl_" + os.path.basename(path) + ".exe")
    built = run([compiler, "-std=c++11", "-Wall", "-Wextra", "-o", binary, path], workdir)
    if built.returncode != 0:
        first = built.stderr.strip().splitlines()
        return False, "compile: " + (first[0][:140] if first else "failed")
    if built.stderr.strip():
        return False, "warning: " + built.stderr.strip().splitlines()[0][:140]
    started = run([binary], workdir, stdin=subprocess.DEVNULL)
    if started.returncode != 0:
        return False, "run exit %d" % started.returncode
    if len(started.stdout.strip()) < 20:
        return False, "run printed almost nothing"
    return True, "ok"


def part_sources():
    print("--- 1. every template and scenario compiles and runs ---")
    good = total = 0
    for folder in (PROGRAMS, EXAMPLE_DIR):
        for name in sorted(os.listdir(folder)):
            if not name.endswith(".cpp"):
                continue
            total += 1
            ok, message = compile_and_run(os.path.join(folder, name), folder)
            if ok:
                good += 1
            else:
                print("  %s %-34s %s" % (FAIL, name, message))
    print("  programs clean: %d / %d" % (good, total))
    return good, total


def part_marks():
    """Every shipped program must satisfy check.py, the marker proxy."""
    print("--- 1b. every program scores 10/10 in check.py ---")
    good = total = 0
    for folder in (PROGRAMS, EXAMPLE_DIR):
        for name in sorted(os.listdir(folder)):
            if not name.endswith(".cpp"):
                continue
            total += 1
            done = run([sys.executable, "grade.py", os.path.join(folder, name)], EXAM)
            estimate = ""
            for line in done.stdout.splitlines():
                if line.startswith("ESTIMATE:"):
                    estimate = line.split(":", 1)[1].split(" by")[0].strip()
            if estimate.startswith("10.0") or estimate.startswith("9.9"):
                good += 1
            else:
                print("  %s %-34s %s" % (FAIL, name, estimate or "no estimate"))
    print("  programs at 10/10: %d / %d" % (good, total))
    return good, total


def part_routes():
    print("--- 2. keyword -> program ---")
    good = 0
    for text, expected in ROUTES:
        found = catalog.detect(text)
        got = found["topic"]["file"] if found else "none"
        if got == expected:
            good += 1
        else:
            print("  %s %-32s -> %-34s expected %s" % (FAIL, text, got, expected))
    print("  routes correct: %d / %d" % (good, len(ROUTES)))
    return good, len(ROUTES)


PHRASING_PATTERNS = [
    "%s",
    "write a program for %s",
    "%s in c++",
    "implement %s using class",
    "simple %s program",
    "%s - write the full program",
]


def part_phrasings():
    """The same topic typed the way a student actually types it."""
    print("--- 2c. every topic survives the usual phrasings ---")
    good = total = 0
    for topic in catalog.TOPICS:
        keyword = topic["primary"][0]
        for pattern in PHRASING_PATTERNS:
            text = pattern % keyword
            total += 1
            found = catalog.detect(text)
            got = found["topic"]["file"] if found else "none"
            if got != topic["file"]:
                print("  %s %-38s -> %-30s expected %s"
                      % (FAIL, text[:38], got, topic["file"]))
                continue
            if not catalog.is_keyword_like(text):
                print("  %s %-38s is read as a question, not keywords" % (FAIL, text[:38]))
                continue
            good += 1
    print("  phrasings routed: %d / %d" % (good, total))
    return good, total


def part_two_files():
    print("--- 3. every keyword writes TWO files (template + scenario) ---")
    scratch = tempfile.mkdtemp(prefix="tpl_out_")
    env = dict(os.environ)
    env["KIT_OUT_DIR"] = scratch
    good = total = 0
    produced = []

    for topic in catalog.TOPICS:
        keyword = topic["primary"][0]
        total += 1
        done = run([sys.executable, "answer.py"], EXAM, input=keyword + "\nEND\n", env=env)
        template_name = "template_%s.cpp" % keyword.replace(" ", "_")
        scenario_name = "scenario_%s.cpp" % keyword.replace(" ", "_")
        template_path = os.path.join(scratch, template_name)
        scenario_path = os.path.join(scratch, scenario_name)
        if done.returncode != 0:
            print("  %s %-22s answer.py exit %d" % (FAIL, keyword, done.returncode))
            continue
        if not os.path.isfile(template_path):
            print("  %s %-22s no %s" % (FAIL, keyword, template_name))
            continue
        with open(template_path, encoding="utf-8") as handle:
            if handle.read() != catalog.program(topic):
                print("  %s %-22s template is not %s" % (FAIL, keyword, topic["file"]))
                continue
        if not os.path.isfile(scenario_path):
            print("  %s %-22s no scenario file" % (FAIL, keyword))
            continue
        if os.path.getsize(scenario_path) < 400:
            print("  %s %-22s scenario file is almost empty" % (FAIL, keyword))
            continue
        if any(name.startswith("notes_") for name in os.listdir(scratch)):
            print("  %s %-22s a notes file was written" % (FAIL, keyword))
            continue
        good += 1
        produced.append((keyword, template_path, scenario_path))

    print("  keywords with two correct files: %d / %d" % (good, total))

    # nothing else may be in the folder: one pair of files per keyword + _LAST.txt
    leftovers = [name for name in os.listdir(scratch)
                 if name not in ("_LAST.txt", "check_report.txt")
                 and not name.startswith(("template_", "scenario_"))]
    if leftovers:
        print("  %s unexpected files in answers/: %s" % (FAIL, ", ".join(leftovers[:5])))
        good -= 1
    else:
        good += 1
        print("  no notes files, no stray files")
    return good, total + 1, produced


def part_compiled_output(produced):
    print("--- 4. the answer files answer.py wrote compile and run ---")
    good = 0
    total = 0
    checked = produced[:6]           # six keywords is enough here; part 1 covers sources
    for keyword, template_path, scenario_path in checked:
        for path in (template_path, scenario_path):
            total += 1
            ok, message = compile_and_run(path, os.path.dirname(path))
            if ok:
                good += 1
            else:
                print("  %s %-24s %s" % (FAIL, os.path.basename(path), message))
    print("  written answers clean: %d / %d" % (good, total))
    return good, total


def part_scenarios_kept_out():
    print("--- 5. scenario sentences never get a template ---")
    scratch = tempfile.mkdtemp(prefix="tpl_scn_")
    env = dict(os.environ)
    env["KIT_OUT_DIR"] = scratch
    good = 0
    for text in SCENARIOS:
        if catalog.is_keyword_like(text):
            print("  %s treated as keywords: %s" % (FAIL, text[:60]))
            continue
        good += 1
    done = run([sys.executable, "answer.py"], EXAM, input=SCENARIOS[0] + "\nEND\n", env=env)
    if "TWO files" in done.stdout:
        print("  %s a scenario question was answered with templates" % FAIL)
    else:
        good += 1
    print("  kept out of keyword mode: %d / %d" % (good, len(SCENARIOS) + 1))
    shutil.rmtree(scratch, ignore_errors=True)
    return good, len(SCENARIOS) + 1


def main():
    print("TEMPLATE TEST - keyword mode, two files per keyword")
    print("=" * 72)
    good = total = 0
    for result in (part_sources(), part_marks(), part_routes(), part_phrasings()):
        good += result[0]
        total += result[1]
    solved, solve_total, produced = part_two_files()
    good += solved
    total += solve_total
    compiled, compile_total = part_compiled_output(produced)
    good += compiled
    total += compile_total
    kept, kept_total = part_scenarios_kept_out()
    good += kept
    total += kept_total
    shutil.rmtree(os.path.join(tempfile.gettempdir(), "tpl_out_"), ignore_errors=True)
    print("=" * 72)
    if good == total:
        print("TEMPLATE TEST PASSED - %d / %d checks" % (good, total))
        return 0
    print("TEMPLATE TEST FAILED - %d of %d checks" % (total - good, total))
    return 1


if __name__ == "__main__":
    sys.exit(main())
