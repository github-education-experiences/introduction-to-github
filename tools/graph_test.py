"""Graph questions end to end: parse -> program -> compile -> run -> score.

Each case pastes a real question with an edge table, then checks three things:
the generated program compiles with -Wall -Wextra, it runs, and the numbers it
prints are the ones the hand calculation gives. Grade must be at least 9.6.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(BASE, "DSA_Kit")

CASES = [
    {
        "name": "bfs fewest hops",
        "question": ("A network has 5 computers and these links:\n"
                     "0 1\n0 2\n1 3\n2 4\n3 4\n"
                     "Find the fewest hops from computer 0 to computer 4 using BFS."),
        "expect": ["Hops   : 2", "path (fewest hops): N0 -> N2 -> N4"],
    },
    {
        "name": "dfs path",
        "question": ("A maze of 4 rooms is connected like this:\n"
                     "0 1\n0 2\n1 3\n2 3\n"
                     "Print the DFS traversal from room 0."),
        "expect": ["DFS path: N0"],
    },
    {
        "name": "dijkstra distances",
        "question": ("A city map has 5 vertices and these roads:\n"
                     "0 1 4\n0 2 2\n1 2 5\n1 3 10\n2 4 3\n3 4 4\n"
                     "Find the shortest path from city 0 to every other city using Dijkstra."),
        "expect": ["distance N0 = 0", "distance N2 = 2", "distance N4 = 5",
                   "Total distance = 5"],
    },
    {
        "name": "prim mst",
        "question": ("A campus has 4 buildings and the wiring cost between them:\n"
                     "0 1 1\n0 2 4\n1 2 2\n1 3 6\n2 3 3\n"
                     "Find the minimum spanning tree using Prim and print the total cost."),
        "expect": ["MST edges = 3", "Total weight = 6"],
    },
    {
        "name": "kruskal mst",
        "question": ("A road project connects 4 towns with these link costs:\n"
                     "0 1 1\n0 2 4\n1 2 2\n1 3 6\n2 3 3\n"
                     "Use Kruskal to find the minimum spanning tree and its total cost."),
        "expect": ["MST edges = 3", "Total weight = 6"],
    },
    {
        "name": "topological order",
        "question": ("A build system has 4 tasks and these directed dependencies:\n"
                     "0 1\n0 2\n1 3\n2 3\n"
                     "Print the topological order using Kahn's algorithm."),
        "expect": ["Topological order: N0 -> "],
    },
    {
        "name": "directed cycle",
        "question": ("A dependency graph has 3 nodes and these directed edges:\n"
                     "0 1\n1 2\n2 0\n"
                     "Detect whether the graph has a cycle."),
        "expect": ["Cycle detected: N0 -> N1 -> N2 -> N0"],
    },
]


def run(args, cwd, stdin=None, timeout=180):
    return subprocess.run(args, cwd=cwd, input=stdin, capture_output=True,
                          text=True, timeout=timeout)


def main():
    scratch = tempfile.mkdtemp(prefix="graph_out_")
    env = dict(os.environ)
    env["KIT_OUT_DIR"] = scratch
    env.pop("PYTHONPATH", None)

    good = 0
    print("GRAPH TEST - %d questions, compiled, run and scored" % len(CASES))
    print("=" * 74)
    for case in CASES:
        for name in os.listdir(scratch):
            if name != "_LAST.txt":
                os.remove(os.path.join(scratch, name))
        ask = subprocess.run([sys.executable, "answer.py"], cwd=PKG,
                             input=case["question"] + "\nEND\n", capture_output=True,
                             text=True, env=env, timeout=180)
        files = [n for n in os.listdir(scratch) if n.endswith(".cpp")]
        if ask.returncode != 0 or len(files) != 1:
            print("  FAIL %-22s answer.py produced %s" % (case["name"], files))
            continue
        path = os.path.join(scratch, files[0])
        binary = os.path.join(scratch, "prog")
        built = run(["g++", "-std=c++11", "-Wall", "-Wextra", "-o", binary, path], PKG)
        if built.returncode != 0 or built.stderr.strip():
            print("  FAIL %-22s compile: %s" % (case["name"], built.stderr.strip()[:90]))
            continue
        ran = run([binary], scratch, timeout=60)
        if ran.returncode != 0:
            print("  FAIL %-22s run exit %d" % (case["name"], ran.returncode))
            continue
        missing = [needle for needle in case["expect"] if needle not in ran.stdout]
        graded = run([sys.executable, "grade.py", path], PKG)
        mark = re.search(r"ESTIMATE: ([\d.]+)", graded.stdout)
        score = float(mark.group(1)) if mark else 0.0
        if missing:
            print("  FAIL %-22s missing output: %s" % (case["name"], missing))
            continue
        if score < 9.6:
            print("  FAIL %-22s score %.1f" % (case["name"], score))
            continue
        good += 1
        print("  ok   %-22s compiles, runs, %.1f/10, %s"
              % (case["name"], score, files[0][:38]))

    print("=" * 74)
    if good == len(CASES):
        print("GRAPH TEST PASSED - %d / %d" % (good, len(CASES)))
        shutil.rmtree(scratch, ignore_errors=True)
        return 0
    print("GRAPH TEST FAILED - %d / %d" % (good, len(CASES)))
    return 1


if __name__ == "__main__":
    sys.exit(main())
