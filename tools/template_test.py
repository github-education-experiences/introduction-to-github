"""Test the keyword -> template path, end to end.

Three things are proved here:

1. every program in Exam_AI/programs/ compiles with -Wall -Wextra and really
   runs (exit code 0, real output), so a template is never dead code;
2. the keyword table sends each phrasing to the right program - including the
   case that started this ("heap" must give the heap structure, "heap sort"
   the sorting file);
3. solve.py itself writes one file per keyword into answers/ and never
   overwrites the previous one, and a real scenario sentence does NOT get a
   template.

Run:  python tools/template_test.py            (all three parts)
      python tools/template_test.py --compile  (compiler part only)
"""

import os
import shutil
import subprocess
import sys
import tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXAM = os.path.join(BASE, "Exam_AI")
PROGRAMS = os.path.join(EXAM, "programs")
sys.path.insert(0, EXAM)

import templates                                        # noqa: E402

PASS = "PASS"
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

# these must NOT become a blank template: they are real scenario questions
SCENARIOS = [
    "A queue is built using two stacks. Write the enqueue and dequeue code.",
    "Detect the start of a loop in a linked list using Floyd's algorithm.",
    "A warehouse has a stack of 12 plates. Write a program that pushes 5 and pops 2.",
    "Given the graph 0:1 1:2 2:3 0:2, write a program that finds the shortest path.",
    "Write a C++ program that implements a stack using an array and checks whether a",
]


def run(command, cwd):
    return subprocess.run(command, cwd=cwd, capture_output=True, text=True, timeout=600)


def part_compile():
    print("--- 1. every template compiles and runs ---")
    compiler = shutil.which("g++") or shutil.which("clang++")
    if not compiler:
        print("     no compiler here - skipped (the student's PC runs this check)")
        return 0, 0
    failed = 0
    total = 0
    for name in sorted(os.listdir(PROGRAMS)):
        if not name.endswith(".cpp"):
            continue
        total += 1
        binary = os.path.join(tempfile.gettempdir(), "tpl_" + name + ".exe")
        built = run([compiler, "-std=c++11", "-Wall", "-Wextra", "-o", binary,
                     os.path.join(PROGRAMS, name)], PROGRAMS)
        if built.returncode != 0:
            print("  %s %s (compile)" % (FAIL, name))
            print("     " + built.stderr.strip().splitlines()[0][:160] if built.stderr.strip() else "")
            failed += 1
            continue
        if built.stderr.strip():
            print("  %s %s (warnings)" % (FAIL, name))
            print("     " + built.stderr.strip().splitlines()[0][:160])
            failed += 1
            continue
        ran = run([binary], PROGRAMS)
        if ran.returncode != 0 or len(ran.stdout.strip()) < 20:
            print("  %s %s (run, exit %d)" % (FAIL, name, ran.returncode))
            failed += 1
            continue
    print("  templates compiled and run: %d / %d" % (total - failed, total))
    return total - failed, total


def part_routes():
    print("--- 2. keyword -> program ---")
    failed = 0
    for text, expected in ROUTES:
        found = templates.detect(text)
        got = found["topic"]["file"] if found else "none"
        ok = got == expected
        if not ok:
            failed += 1
            print("  %s %-32s -> %-34s expected %s" % (FAIL, text, got, expected))
    print("  routes correct: %d / %d" % (len(ROUTES) - failed, len(ROUTES)))

    print("--- 2b. scenario sentences are not turned into templates ---")
    scenario_failed = 0
    for text in SCENARIOS:
        if templates.is_keyword_like(text):
            scenario_failed += 1
            print("  %s scenario treated as keywords: %s" % (FAIL, text[:60]))
    print("  scenarios kept out of template mode: %d / %d"
          % (len(SCENARIOS) - scenario_failed, len(SCENARIOS)))
    return len(ROUTES) - failed + len(SCENARIOS) - scenario_failed, len(ROUTES) + len(SCENARIOS)


def part_solver():
    print("--- 3. solve.py writes one answer file per keyword ---")
    scratch = tempfile.mkdtemp(prefix="tpl_out_")
    env = dict(os.environ)
    env["EXAM_AI_OUT"] = scratch
    keywords = ["heap", "avl", "hashing", "queue", "heap sort"]
    failed = 0
    for text in keywords:
        done = subprocess.run([sys.executable, "solve.py"], cwd=EXAM, input=text + "\nEND\n",
                              capture_output=True, text=True, env=env, timeout=600)
        if done.returncode != 0:
            print("  %s solve.py failed on %r" % (FAIL, text))
            failed += 1
    written = sorted(name for name in os.listdir(scratch) if name.endswith(".cpp"))
    if len(written) != len(keywords):
        print("  %s expected %d answer files, found %d: %s"
              % (FAIL, len(keywords), len(written), ", ".join(written)))
        failed += 1
    else:
        print("  %d keywords -> %d separate files, nothing overwritten" % (len(keywords), len(written)))

    # the file content must be the template itself, byte for byte
    match = 0
    for name in written:
        with open(os.path.join(scratch, name), encoding="utf-8") as handle:
            body = handle.read()
        if any(body == templates.program(topic) for topic in templates.TOPICS):
            match += 1
    if match != len(written):
        print("  %s %d of %d answer files are not an exact template"
              % (FAIL, len(written) - match, len(written)))
        failed += 1
    else:
        print("  every answer file is exactly a template from programs/")

    # a real scenario sentence must not land in template mode
    done = subprocess.run([sys.executable, "solve.py"], cwd=EXAM,
                          input=SCENARIOS[0] + "\nEND\n", capture_output=True,
                          text=True, env=env, timeout=600)
    if "keywords -> complete template" in done.stdout:
        print("  %s a scenario question was answered with a template" % FAIL)
        failed += 1
    else:
        print("  a scenario question still goes to the normal path")

    shutil.rmtree(scratch, ignore_errors=True)
    return len(keywords) + 3 - failed, len(keywords) + 3


def main():
    only_compile = "--compile" in sys.argv
    print("TEMPLATE TEST - keyword mode, programs and answer files")
    print("=" * 72)
    if only_compile:
        good, total = part_compile()
    else:
        compiled, compile_total = part_compile()
        routed, route_total = part_routes()
        solved, solve_total = part_solver()
        good = compiled + routed + solved
        total = compile_total + route_total + solve_total
    print("=" * 72)
    if good == total:
        print("TEMPLATE TEST PASSED - %d / %d checks" % (good, total))
        return 0
    print("TEMPLATE TEST FAILED - %d of %d checks" % (total - good, total))
    return 1


if __name__ == "__main__":
    sys.exit(main())
