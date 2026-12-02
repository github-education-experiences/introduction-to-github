#!/usr/bin/env python3
"""Rubric evaluation harness for Exam_AI.

What it does
------------
1. Generates hundreds of exam-style questions (graphs, data-structure code,
   8086 assembly) with randomised but reproducible data.
2. Runs the real solver (`Exam_AI/solve.py`) on every question, exactly as the
   student would.
3. Grades the produced answer against a written rubric - the same rows a human
   marker uses ("BFS using a queue", "WHITE/GREY/BLACK colouring", "parent and
   distance arrays", "unreachable handling", ...), plus a behaviour test: the
   emitted C++ is compiled, executed, and its printed route / hops / cycle is
   compared with an independent reference implementation.
4. Prints a score per case (0-10) and a per-family summary, and writes
   `report.json` with every failing rubric item.

Usage
-----
    python3 tools/rubric_eval.py              # full run (~400 cases)
    python3 tools/rubric_eval.py --quick      # ~80 cases, faster
    python3 tools/rubric_eval.py --family bfs # one family only
"""

import argparse
import itertools
import json
import os
import random
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "Exam_AI")
SOLVER = os.path.join(PKG, "solve.py")
VAULT = os.path.join(PKG, "vault")
REPORT = os.path.join(ROOT, "tools", "report.json")
CXX = "g++"
STD = "-std=c++11"

# ---------------------------------------------------------------------------
# independent reference implementations (deliberately not imported from solve.py,
# so the harness cannot "agree with itself")
# ---------------------------------------------------------------------------


def ref_adjacency(edges, directed):
    adj = {}
    for a, b, _w in edges:
        adj.setdefault(a, []).insert(0, (b, _w))
        if not directed:
            adj.setdefault(b, []).insert(0, (a, _w))
        else:
            adj.setdefault(b, [])
    return adj


def ref_bfs(edges, directed, nodes, start):
    adj = ref_adjacency(edges, directed)
    dist = {n: None for n in nodes}
    parent = {n: None for n in nodes}
    order = []
    queue = [start]
    dist[start] = 0
    while queue:
        node = queue.pop(0)
        order.append(node)
        for nxt, _w in adj.get(node, []):
            if dist.get(nxt) is None:
                dist[nxt] = dist[node] + 1
                parent[nxt] = node
                queue.append(nxt)
    return order, dist, parent, adj


def ref_path(parent, goal):
    if parent.get(goal) is None and goal not in ():
        route = [goal]
        return route if parent.get(goal) is None else []
    route = []
    node = goal
    while node is not None:
        route.append(node)
        node = parent[node]
    route.reverse()
    return route


def ref_dfs(edges, directed, nodes, start, goal):
    adj = ref_adjacency(edges, directed)
    visited = set()
    path = []
    found = {"done": False}

    def walk(node):
        visited.add(node)
        path.append(node)
        if node == goal:
            found["done"] = True
            return True
        for nxt, _w in adj.get(node, []):
            if nxt not in visited and walk(nxt):
                return True
        path.pop()
        return False

    walk(start)
    return (path if found["done"] else None), adj


def ref_dijkstra(edges, directed, nodes, start):
    adj = ref_adjacency(edges, directed)
    dist = {n: None for n in nodes}
    parent = {n: None for n in nodes}
    dist[start] = 0
    unvisited = list(nodes)
    while unvisited:
        best = None
        for n in unvisited:
            if dist[n] is not None and (best is None or dist[n] < dist[best]):
                best = n
        if best is None:
            break
        unvisited.remove(best)
        for nxt, w in adj.get(best, []):
            candidate = dist[best] + w
            if dist[nxt] is None or candidate < dist[nxt]:
                dist[nxt] = candidate
                parent[nxt] = best
    return dist, parent, adj


def ref_cycle(edges, directed, nodes):
    adj = ref_adjacency(edges, directed)
    colour = {n: 0 for n in nodes}

    def visit(node):
        colour[node] = 1
        for nxt, _w in adj.get(node, []):
            if colour.get(nxt, 0) == 1:
                return True
            if colour.get(nxt, 0) == 0 and visit(nxt):
                return True
        colour[node] = 2
        return False

    for n in nodes:
        if colour.get(n, 0) == 0 and visit(n):
            return True
    return False


# ---------------------------------------------------------------------------
# question builders
# ---------------------------------------------------------------------------


def graph_text(nodes, edges, names, directed, label_style):
    lines = []
    for index, node in enumerate(nodes):
        lines.append("%d: %s" % (node, names[node]))
    lines.append("")
    for a, b, w in edges:
        if label_style == 0:
            lines.append("%d -> %d (%d)" % (a, b, w))
        elif label_style == 1:
            lines.append("%d %d %d" % (a, b, w))
        elif label_style == 2:
            lines.append("%d -> %d  weight %d" % (a, b, w))
        else:
            lines.append("%d,%d,%d" % (a, b, w))
    body = "\n".join(lines)
    if not directed:
        body = body.replace("->", "--")
    return body


PHRASINGS = {
    "bfs": [
        "Implement BFS on the {kindgraph} below, stored as a static-array adjacency list. "
        "Use a queue and colour the nodes WHITE, GREY and BLACK. Keep parent[] and "
        "distance[] arrays, print the BFS traversal order, then print the shortest path "
        "in hops from {start_name} to {goal_name} and say what happens if the destination "
        "is unreachable.",
        "Task 1: breadth first search from {start_name} to {goal_name}. Use the static "
        "array adjacency list from the lecture. Show the queue based traversal, the "
        "WHITE/GREY/BLACK colouring, the parent and distance arrays, the BFS order, the "
        "shortest path in hops and handle an unreachable destination.",
        "Using BFS, find the minimum number of hops from {start_name} to {goal_name} in "
        "the {kindgraph} below. Represent the graph with a static array adjacency list, "
        "use a queue, track visited nodes with three colours, keep parent[] and dist[] "
        "so the path can be reconstructed, print the traversal order, and report an "
        "unreachable destination instead of crashing.",
        "Write a C++ program that runs a level order (BFS) traversal of the {kindgraph} "
        "and prints the number of edges between {start_name} and {goal_name}. Static "
        "array adjacency list, queue, colour array, parent and distance arrays, the "
        "traversal order, the reconstructed path and an unreachable case.",
    ],
    "dfs": [
        "Write a C++ program that performs DFS on the {kindgraph} below starting at "
        "{start_name}. Use a static array adjacency list and recursion, print the DFS "
        "order, and print the path from {start_name} to {goal_name}.",
        "Implement depth first search with a stack-free recursive function on the "
        "{kindgraph}. Start at {start_name}, print the traversal order and the path to "
        "{goal_name} with its number of hops.",
        "Using DFS, find a route from {start_name} to {goal_name} in the {kindgraph}. "
        "Adjacency list must be a static array of edges, recursion only, visited array, "
        "print the DFS order and the route.",
    ],
    "dijkstra": [
        "Implement Dijkstra's algorithm on the weighted {kindgraph} below. Start at "
        "{start_name} and print the shortest distance to every node, then the shortest "
        "path to {goal_name}. The weights are distances in km.",
        "Find the minimum total distance from {start_name} to {goal_name} in the "
        "weighted {kindgraph}. Use Dijkstra with a distance array and a parent array, "
        "and print the route together with its total cost.",
        "A delivery company needs the cheapest route in the {kindgraph}. Weights are the "
        "cost of each road. Apply Dijkstra's algorithm from {start_name}, print all "
        "distances and the cheapest path to {goal_name}.",
    ],
    "cycle": [
        "Detect whether the {kindgraph} below contains a cycle. Use DFS with "
        "WHITE/GREY/BLACK colouring and print the cycle if one exists.",
        "Write a C++ program that checks the {kindgraph} for a cycle using three colour "
        "marking and prints the nodes of the cycle.",
        "Is there a circular route in the {kindgraph}? Implement cycle detection with "
        "recursive DFS and colour states, print the cycle path when found.",
    ],
}

KIND = {True: "directed graph", False: "undirected graph"}

NAME_SETS = [
    ["START", "OUTBACK", "MEDITERRANO", "MONOLITHIC", "LAST_RESORT", "FINISH", "HARBOUR", "RIDGE"],
    ["A", "B", "C", "D", "E", "F", "G", "H"],
    ["AIRPORT", "BYPASS", "CANAL_ROAD", "CLOCK_TOWER", "DOCKS", "EAST_GATE", "FARM", "GARAGE"],
    ["N0", "N1", "N2", "N3", "N4", "N5", "N6", "N7"],
]


def make_graph(rng, size, directed, extra_edges, disconnected):
    nodes = list(range(size))
    edges = []
    for node in range(1, size):
        parent = rng.randrange(0, node)
        edges.append((parent, node, rng.randrange(5, 90)))
    for _ in range(extra_edges):
        a = rng.randrange(0, size)
        b = rng.randrange(0, size)
        if a != b:
            edges.append((a, b, rng.randrange(5, 90)))
    seen = set()
    clean = []
    for e in edges:
        if e[:2] in seen:
            continue
        seen.add(e[:2])
        clean.append(e)
    if disconnected and size >= 4:
        # strip every edge that can reach the last node -> it becomes unreachable
        goal = size - 1
        clean = [e for e in clean if e[1] != goal and e[0] != goal]
    return nodes, clean


def build_graph_cases(count, rng, families):
    cases = []
    phrase_index = 0
    for family in families:
        for trial in range(count):
            directed = rng.random() < 0.75
            size = rng.randrange(4, 9)
            disconnected = family in ("bfs", "dijkstra") and trial % 7 == 3
            nodes, edges = make_graph(rng, size, directed, rng.randrange(0, 4), disconnected)
            names = {}
            name_set = NAME_SETS[trial % len(NAME_SETS)]
            for position, node in enumerate(nodes):
                names[node] = name_set[position % len(name_set)]
            template = PHRASINGS[family][phrase_index % len(PHRASINGS[family])]
            phrase_index += 1
            start, goal = nodes[0], nodes[-1]
            question = template.format(
                kindgraph=KIND[directed],
                start_name=names[start],
                goal_name=names[goal],
            )
            question += "\n\n" + graph_text(nodes, edges, names, directed, trial % 4)
            cases.append({
                "id": "graph-%s-%03d" % (family, trial),
                "family": "graph_" + family,
                "task": family,
                "question": question,
                "nodes": nodes,
                "edges": edges,
                "directed": directed,
                "names": {str(k): v for k, v in names.items()},
                "start": start,
                "goal": goal,
            })
    return cases


def build_name_cases(count, rng):
    """Same graphs, but the edge table is written with NAMES, not indices.
    Exam papers often do this ('Airport -> Bypass (32)')."""
    cases = []
    phrases = [
        "Implement BFS from {start} to {goal} on the {kind} below. Static array "
        "adjacency list, queue, WHITE/GREY/BLACK colours, parent and distance "
        "arrays, traversal order, shortest path in hops, unreachable handling.",
        "Find the minimum number of hops from {start} to {goal} using BFS in the "
        "{kind}. Use a queue and three colours, keep parent[] and dist[], print "
        "the traversal order and the path.",
        "Using Dijkstra, find the shortest distance from {start} to {goal} in the "
        "weighted {kind}. The numbers in brackets are the weights in km.",
    ]
    for trial in range(count):
        directed = trial % 3 != 2
        size = rng.randrange(4, 8)
        nodes, edges = make_graph(rng, size, directed, rng.randrange(1, 4), False)
        name_set = NAME_SETS[trial % len(NAME_SETS)]
        names = {node: name_set[pos % len(name_set)] for pos, node in enumerate(nodes)}
        style = trial % len(phrases)
        question = phrases[style].format(
            start=names[nodes[0]], goal=names[nodes[-1]], kind=KIND[directed])
        table = ["%s %s %s (%d)" % (names[a], "->" if directed else "--", names[b], w)
                 for a, b, w in edges]
        question += "\n\n" + "\n".join(table)
        kind = "graph_bfs" if style < 2 else "graph_dijkstra"
        cases.append({
            "id": "names-%03d" % trial,
            "family": "graph_names",
            "kind": kind,
            "task": "bfs" if style < 2 else "dijkstra",
            "question": question,
            "nodes": nodes,
            "edges": edges,
            "directed": directed,
            "names": {str(k): v for k, v in names.items()},
            "start": nodes[0],
            "goal": nodes[-1],
        })
    return cases


def build_matrix_cases(count, rng):
    """Adjacency matrix input: a block of N rows of N numbers."""
    cases = []
    for trial in range(count):
        directed = trial % 2 == 0
        size = rng.randrange(4, 7)
        nodes = list(range(size))
        edges = []
        matrix = [[0] * size for _ in range(size)]
        for node in range(1, size):
            parent = rng.randrange(0, node)
            weight = 1
            edges.append((parent, node, weight))
            matrix[parent][node] = weight
            if not directed:
                matrix[node][parent] = weight
        task = "bfs" if trial % 2 == 0 else "dfs"
        question = ("The graph is given as an adjacency matrix. Rows and columns are "
                    "in the order 0, 1, ..., %d.\n\n" % (size - 1))
        question += "\n".join(" ".join(str(v) for v in row) for row in matrix)
        question += "\n\n"
        if task == "bfs":
            question += ("Implement BFS from 0 to %d. Static array adjacency list, queue, "
                         "WHITE/GREY/BLACK colours, parent and distance arrays, traversal "
                         "order, shortest path in hops, unreachable handling." % (size - 1))
        else:
            question += ("Perform DFS from 0 and print the path to %d. Use recursion and "
                         "a visited array." % (size - 1))
        cases.append({
            "id": "matrix-%03d" % trial,
            "family": "graph_matrix",
            "kind": "graph_bfs" if task == "bfs" else "graph_dfs",
            "task": task,
            "question": question,
            "nodes": nodes,
            "edges": edges,
            "directed": directed,
            "names": {str(n): "N%d" % n for n in nodes},
            "start": 0,
            "goal": size - 1,
        })
    return cases


def build_multi_cases(count, rng):
    """Two tasks in one question: BFS path + cycle detection."""
    cases = []
    for trial in range(count):
        directed = trial % 2 == 0
        size = rng.randrange(4, 8)
        nodes, edges = make_graph(rng, size, directed, rng.randrange(0, 3), False)
        name_set = NAME_SETS[trial % len(NAME_SETS)]
        names = {node: name_set[pos % len(name_set)] for pos, node in enumerate(nodes)}
        question = ("Task 1: implement BFS from %s to %s on the %s below with a queue, "
                    "WHITE/GREY/BLACK colours, parent and distance arrays, traversal order "
                    "and shortest path in hops.\nTask 2: detect whether the graph contains "
                    "a cycle using three colour marking and print the cycle.\n\n"
                    % (names[nodes[0]], names[nodes[-1]], KIND[directed]))
        question += graph_text(nodes, edges, names, directed, trial % 4)
        cases.append({
            "id": "multi-%03d" % trial,
            "family": "graph_multi",
            "kind": "multi",
            "task": "bfs",
            "question": question,
            "nodes": nodes,
            "edges": edges,
            "directed": directed,
            "names": {str(k): v for k, v in names.items()},
            "start": nodes[0],
            "goal": nodes[-1],
        })
    return cases


EDGE_FORMATS = [
    ("%d : %d (%d)", True),      # 0 : 1 (32)
    ("%d -> %d", False),         # 0 -> 1   (no weight)
    ("Edge %d to %d cost %d", True),
    ("%d => %d => %d", True),
    ("%d\t%d\t%d", True),
    ("%d | %d | %d", True),
    ("%d to %d weight %d", True),
    ("%d %d (%d)", True),
]


def build_format_cases(count, rng):
    """The same question written with eight different edge-table formats."""
    cases = []
    for trial in range(count):
        directed = True
        size = rng.randrange(4, 7)
        nodes, edges = make_graph(rng, size, directed, rng.randrange(1, 3), False)
        name_set = NAME_SETS[trial % len(NAME_SETS)]
        names = {node: name_set[pos % len(name_set)] for pos, node in enumerate(nodes)}
        style = trial % len(EDGE_FORMATS)
        template, weighted = EDGE_FORMATS[style]
        task = "bfs" if trial % 2 == 0 else "dijkstra"
        if task == "bfs":
            question = ("Implement BFS from %s to %s on the directed graph below. Static "
                        "array adjacency list, queue, WHITE/GREY/BLACK colours, parent and "
                        "distance arrays, traversal order, shortest path in hops, "
                        "unreachable handling." % (names[nodes[0]], names[nodes[-1]]))
        else:
            question = ("Using Dijkstra, find the shortest distance from %s to %s in the "
                        "weighted directed graph. Weights are in km."
                        % (names[nodes[0]], names[nodes[-1]]))
        if not weighted:
            # the question prints no weights, so every edge really is weight 1
            edges = [(a, b, 1) for a, b, _w in edges]
        table = []
        for a, b, w in edges:
            table.append(template % ((a, b, w) if weighted else (a, b)))
        question += "\n\n" + "\n".join("%d: %s" % (n, names[n]) for n in nodes)
        question += "\n\n" + "\n".join(table)
        cases.append({
            "id": "fmt-%03d" % trial,
            "family": "graph_format",
            "kind": "graph_bfs" if task == "bfs" else "graph_dijkstra",
            "task": task,
            "question": question,
            "nodes": nodes,
            "edges": edges,
            "directed": directed,
            "names": {str(k): v for k, v in names.items()},
            "start": nodes[0],
            "goal": nodes[-1],
        })
    return cases


def build_large_cases(count, rng):
    """Larger graphs (12-16 nodes) so the static arrays and queue sizes matter."""
    cases = []
    for trial in range(count):
        directed = trial % 2 == 0
        size = rng.randrange(12, 17)
        nodes, edges = make_graph(rng, size, directed, rng.randrange(4, 10), False)
        name_set = NAME_SETS[trial % len(NAME_SETS)]
        names = {}
        for pos, node in enumerate(nodes):
            if pos < len(name_set):
                names[node] = name_set[pos]
            else:
                names[node] = "%s%d" % (name_set[0][:2], pos)
        task = "bfs" if trial % 2 == 0 else "dijkstra"
        if task == "bfs":
            question = ("Implement BFS from %s to %s on the %s below with a queue, "
                        "WHITE/GREY/BLACK colouring, parent and distance arrays, the "
                        "traversal order, the shortest path in hops and unreachable "
                        "handling." % (names[nodes[0]], names[nodes[-1]], KIND[directed]))
        else:
            question = ("Apply Dijkstra from %s and print the shortest distance to every "
                        "node and the path to %s in the weighted %s."
                        % (names[nodes[0]], names[nodes[-1]], KIND[directed]))
        question += "\n\n" + "\n".join("%d: %s" % (n, names[n]) for n in nodes)
        question += "\n\n" + "\n".join("%d -> %d (%d)" % e for e in edges)
        cases.append({
            "id": "large-%03d" % trial,
            "family": "graph_large",
            "kind": "graph_bfs" if task == "bfs" else "graph_dijkstra",
            "task": task,
            "question": question,
            "nodes": nodes,
            "edges": edges,
            "directed": directed,
            "names": {str(k): v for k, v in names.items()},
            "start": nodes[0],
            "goal": nodes[-1],
        })
    return cases


SPEC_STACK_QUESTIONS = [
    ("Write a C++ program that implements a stack using a fixed size array. The class must be "
     "named {cls} and must use a variable {top} initialised to -1. Implement push, pop, peek, "
     "isEmpty, isFull and display. Handle stack overflow and underflow by printing an error "
     "message. Demonstrate every operation in main()."),
    ("Implement a stack of integers with a fixed-size array (capacity {cap}). Name the class "
     "{cls} and use {top} = -1 for an empty stack. Provide push, pop, peek and display. "
     "Print an overflow message when full and an underflow message when empty."),
    ("Create class {cls}: array-based stack, capacity {cap}, {top} starting at -1, with push, "
     "pop, peek, isEmpty, isFull and display. main() must show a normal push/pop sequence and "
     "then trigger overflow and underflow."),
]

SPEC_QUEUE_QUESTIONS = [
    ("Write a C++ program for a circular queue using a fixed size array of {cap} elements. "
     "The class must be named {cls}. Implement enqueue, dequeue, isEmpty, isFull and display. "
     "Print a queue overflow message when full and a queue underflow message when empty, and "
     "demonstrate both in main()."),
    ("Implement class {cls} as an array based queue with front and rear indices, capacity "
     "{cap}. It needs enqueue, dequeue, display and overflow/underflow messages. Show the "
     "operations in main()."),
]

SPEC_LIST_QUESTIONS = [
    ("Write a C++ program with class {cls} for a singly linked list of integers. It must "
     "insert at the end, insert at the start, delete a value, search for a value and display "
     "the list. Print a message when a value to delete is not found. Demonstrate everything "
     "in main()."),
]


SPEC_BST = [
    "Write a program to insert and search in a binary search tree.",
    "Write a C++ program with class {cls}: insert nodes, search a value, show inorder, "
    "preorder and postorder traversal, delete a node and print the height.",
    "Implement class {cls} for a binary search tree with insert, search and inorder "
    "traversal only.",
]

SPEC_LINKED = [
    ("Implement a linked stack using dynamic memory. Class {cls}, with push, pop, peek, "
     "isEmpty and display. Print an underflow message when popping an empty stack."),
]

SPEC_MINIMAL = [
    ("Implement only what is asked: class {cls}, array based stack, capacity {cap}, {top} = -1, "
     "methods push, pop and display. main() must show a push, a pop and the final stack."),
]


def build_spec_cases(count, rng):
    """One container per question - exactly the kind of question that used to
    return a whole reference file."""
    cases = []
    class_names = ["Stack", "ArrayStack", "MyStack"]
    top_names = ["top", "topIndex"]
    for trial in range(count):
        kind = trial % 4
        if kind == 3:
            cls = ["LinkedStack", "NodeStack"][trial % 2]
            question = SPEC_LINKED[0].format(cls=cls)
            cases.append({
                "id": "spec-stack-linked-%03d" % trial, "family": "spec_stack",
                "kind": "spec", "task": "stack", "spec_kind": "stack",
                "question": question, "class_name": cls, "capacity": 10,
                "top_name": "top", "storage": "linked"})
            continue
        if kind == 0:
            cls = class_names[trial % len(class_names)]
            top = top_names[trial % len(top_names)]
            index = trial % len(SPEC_STACK_QUESTIONS)
            template = SPEC_STACK_QUESTIONS[index]
            capacity = 10 if index == 0 else [5, 8][index % 2]
            question = template.format(cls=cls, top=top, cap=capacity)
            family, task = "stack", "stack"
            names = {"class": cls, "top": top, "capacity": capacity}
        elif kind == 1:
            cls = ["Queue", "CircularQueue", "MyQueue"][trial % 3]
            capacity = [4, 6, 8][trial % 3]
            template = SPEC_QUEUE_QUESTIONS[trial % len(SPEC_QUEUE_QUESTIONS)]
            question = template.format(cls=cls, cap=capacity)
            if trial % 2:
                pass
                question = ("Write a program with class %s using a fixed size array of %d "
                            "elements: enqueue, dequeue, isEmpty, isFull, display, with "
                            "overflow and underflow messages." % (cls, capacity))
            family, task = "queue", "queue"
            names = {"class": cls, "capacity": capacity}
        else:
            cls = ["LinkedList", "List", "MyList"][trial % 3]
            question = SPEC_LIST_QUESTIONS[0].format(cls=cls)
            family, task = "list", "list"
            names = {"class": cls}
        cases.append({
            "id": "spec-%s-%03d" % (family, trial),
            "family": "spec_" + family,
            "kind": "spec",
            "task": task,
            "spec_kind": family,
            "question": question,
            "class_name": names["class"],
            "capacity": names.get("capacity", 10),
            "top_name": names.get("top", "top"),
        })
    extra_questions = [
        ("stack", "Stack", "Implement a stack of 5 elements using an array, class Stack, top = -1, "
                           "push, pop, display, print overflow and underflow messages.", 5),
        ("queue", "MyQueue", "A queue holding 12 items must be implemented with a circular array. "
                             "Class MyQueue with enqueue, dequeue and display.", 12),
        ("queue", "CircularQueue", "Write a C++ program for a ticket counter using a circular queue "
                                   "of 7 elements, class CircularQueue, menu driven, do not use any "
                                   "library queue, and count the total tickets served.", 7),
    ]
    for index, (family, cls, question, capacity) in enumerate(extra_questions):
        cases.append({
            "id": "spec-phrase-%02d" % index, "family": "spec_" + family, "kind": "spec",
            "task": family, "spec_kind": family, "question": question,
            "class_name": cls, "capacity": capacity, "top_name": "top",
        })
    for trial in range(max(3, count // 6)):
        cls = ["BST", "BinarySearchTree", "MyBST"][trial % 3]
        question = SPEC_BST[trial % len(SPEC_BST)].format(cls=cls)
        cases.append({
            "id": "spec-bst-%03d" % trial, "family": "spec_bst", "kind": "spec",
            "task": "tree", "spec_kind": "bst", "question": question,
            "class_name": cls, "capacity": 0, "top_name": "",
            "full": trial % 3 == 1,
        })
    return cases
    return cases


VAULT_CPP_CASES = [
    ("singly linked list insert delete reverse", "01_singly_linked_list.cpp"),
    ("doubly linked list forward backward traversal", "02_doubly_circular_list.cpp"),
    ("stack using array and infix to postfix evaluation", "03_stack_queue_expressions.cpp"),
    ("binary search tree insert search delete with AVL rotation", "04_bst_avl_tree.cpp"),
    ("min heap and max heap with heap sort", "05_min_max_heap.cpp"),
    ("graph dfs path hops distance cycle detection", "06_graph_static_array_dfs_cycle.cpp"),
    ("dijkstra shortest path and prim minimum spanning tree", "07_graph_weighted_dijkstra_prim.cpp"),
    ("merge sort quick sort and binary search", "08_sorting_searching.cpp"),
    ("hash table linear probing insert search delete", "09_hash_table_linear_probing.cpp"),
    ("matrix multiplication transpose and trace", "10_matrix_operations.cpp"),
    ("recursion factorial fibonacci tower of hanoi", "11_recursion_basics.cpp"),
    ("string reverse palindrome and vowel count", "12_string_operations.cpp"),
    ("array insert delete at position and rotate", "13_array_operations.cpp"),
    ("sparse matrix triplet representation transpose", "14_sparse_matrix.cpp"),
    ("polynomial addition and multiplication using array", "15_polynomial_array.cpp"),
    ("linked list detect loop start node and pairwise swap", "16_linked_list_advanced.cpp"),
    ("polynomial addition using linked list", "17_polynomial_linked_list.cpp"),
    ("josephus problem circular linked list elimination", "18_josephus_circular_list.cpp"),
    ("stack applications balanced brackets and postfix", "19_stack_applications.cpp"),
    ("deque and queue using two stacks", "20_queue_applications.cpp"),
    ("binary tree height leaves and mirror", "21_binary_tree_operations.cpp"),
    ("adjacency matrix graph bfs dfs", "22_graph_adjacency_matrix.cpp"),
    ("topological sort kahn algorithm", "23_topological_sort.cpp"),
    ("kruskal minimum spanning tree union find", "24_kruskal_mst.cpp"),
    ("bellman ford negative weight shortest path", "25_bellman_ford_shortest_path.cpp"),
    ("floyd warshall all pairs shortest path", "26_floyd_warshall_all_pairs.cpp"),
    ("hash table separate chaining", "27_hash_table_chaining.cpp"),
    ("linear search binary search interpolation search", "28_searching_algorithms.cpp"),
    ("bubble sort selection sort insertion sort", "29_sorting_elementary.cpp"),
    ("merge sort quick sort heap sort radix sort", "30_sorting_advanced.cpp"),
    ("string matching kmp algorithm", "31_string_algorithms.cpp"),
    ("dynamic programming knapsack lcs", "32_dynamic_programming.cpp"),
    ("reverse linked list and find middle node", "33_linked_list_interview.cpp"),
    ("hash collision quadratic probing double hashing", "34_hash_collision_strategies.cpp"),
    ("level order traversal spiral zigzag", "35_tree_level_order.cpp"),
    ("adjacency matrix powers walks triangle count", "36_graph_matrix_powers.cpp"),
    ("bfs queue contents after every dequeue trace", "37_bfs_queue_trace.cpp"),
    ("dfs discovery finish time low value articulation point", "38_dfs_times_lowlink.cpp"),
    ("maze grid bfs distances shortest routes", "39_maze_bfs_dfs.cpp"),
    ("prim key parent arrays minimum spanning tree", "40_prim_key_parent_mst.cpp"),
    ("long long bank transactions linked list duplicate ids", "41_linked_bank_long_long.cpp"),
]

VAULT_ASM_CASES = [
    ("8086 program to read and print a multi digit number", "01_multidigit_io_boilerplate.asm"),
    ("8086 assembly sum min max average of an array and bubble sort", "02_array_stats_bubble_sort.asm"),
    ("8086 program to reverse a string and check palindrome", "03_strings_reverse_palindrome.asm"),
    ("8086 procedures stack frame recursion factorial", "04_procedures_stack_recursion.asm"),
    ("8086 program to convert string to upper case and lower case", "05_string_case_conversion.asm"),
    ("8086 sum and average of an array of words", "06_sum_average_array.asm"),
    ("8086 recursive factorial program", "07_factorial_recursive.asm"),
    ("8086 model small program with data and code segment", "08_model_small_hello.asm"),
    ("8086 selection sort an array of bytes", "09_selection_sort_array.asm"),
    ("8086 count vowels and consonants in a string", "10_count_vowels.asm"),
    ("8086 linear search in an array", "11_linear_search.asm"),
    ("8086 fibonacci series first ten terms", "12_fibonacci_series.asm"),
    ("8086 prime number check", "13_prime_check.asm"),
    ("8086 string length without library", "14_string_length.asm"),
    ("8086 fibonacci first five stored in memory", "15_fibonacci_memory_store.asm"),
    ("8086 bubble sort roll number digits", "16_bubble_sort_digits.asm"),
    ("8086 number pyramid cumulative sum 506", "17_pyramid_cumulative_sum.asm"),
    ("8086 missing number with duplicates removed", "18_missing_number_duplicates.asm"),
    ("8086 int 10h service 13h coloured text", "19_int10h_colour_text.asm"),
    ("8086 interrupt vector table hook and restore", "20_ivt_hook_restore.asm"),
]

PARAPHRASE_CPP = [
    ("LIFO structure using an array with push, pop and peek", "03_stack_queue_expressions.cpp"),
    ("FIFO structure with enqueue and dequeue, array based", "03_stack_queue_expressions.cpp"),
    ("self balancing tree with LL RR LR RL rotations", "04_bst_avl_tree.cpp"),
    ("shortest path when the graph has negative edge weights", "25_bellman_ford_shortest_path.cpp"),
    ("all pairs shortest path distance matrix", "26_floyd_warshall_all_pairs.cpp"),
    ("detect a loop in a linked list and find the loop start", "01_singly_linked_list.cpp"),
    ("LIFO with linked nodes and dynamic memory", "03_stack_queue_expressions.cpp"),
    ("separate chaining dictionary with load factor", "27_hash_table_chaining.cpp"),
    ("quadratic probing and double hashing collision handling", "34_hash_collision_strategies.cpp"),
    ("level by level and zigzag printing of a tree", "35_tree_level_order.cpp"),
    ("edit distance and longest common subsequence table", "32_dynamic_programming.cpp"),
    ("knuth morris pratt pattern matching with failure table", "31_string_algorithms.cpp"),
    ("queue contents after every dequeue and dist parent arrays", "37_bfs_queue_trace.cpp"),
    ("discovery and finish time with low values for cut vertices", "38_dfs_times_lowlink.cpp"),
    ("walk of length three counted from the adjacency matrix", "36_graph_matrix_powers.cpp"),
    ("shortest route out of a grid maze with walls", "39_maze_bfs_dfs.cpp"),
]

PARAPHRASE_ASM = [
    ("read two numbers and print their sum in 8086 assembly", "01_multidigit_io_boilerplate.asm"),
    ("8086 code to sort an array with bubble sort", "02_array_stats_bubble_sort.asm"),
    ("8086 code that reverses a string typed at the keyboard", "03_strings_reverse_palindrome.asm"),
    ("8086 recursion example using the stack frame", "04_procedures_stack_recursion.asm"),
    ("8086 program that changes lower case letters to capitals", "05_string_case_conversion.asm"),
    ("8086 program to add five words and print the average", "06_sum_average_array.asm"),
    ("8086 code that prints the first ten terms of the series 0 1 1 2 3 5", "12_fibonacci_series.asm"),
    ("8086 code to decide whether a number is prime", "13_prime_check.asm"),
    ("8086 bios video interrupt writing a coloured string", "19_int10h_colour_text.asm"),
    ("8086 hooking the timer interrupt and putting the old vector back", "20_ivt_hook_restore.asm"),
    ("8086 program that adds a pyramid of numbers up to size eleven", "17_pyramid_cumulative_sum.asm"),
]


def build_paraphrase_cases():
    cases = []
    for index, (topic, expected) in enumerate(PARAPHRASE_CPP):
        cases.append({"id": "cs-para-%02d" % index, "family": "cs_vault",
                      "kind": "cs_vault", "task": "vault", "expected_file": expected,
                      "question": topic.capitalize() + ". Write the complete C++ program."})
    for index, (topic, expected) in enumerate(PARAPHRASE_ASM):
        cases.append({"id": "asm-para-%02d" % index, "family": "asm_vault",
                      "kind": "asm_vault", "task": "vault", "expected_file": expected,
                      "question": topic.capitalize() + ". Give the complete program."})
    return cases


PREFIXES = ["", "Write a complete C++ program for ", "Implement ", "Code ",
            "Write a C++ program that does ", "Complete the following: "]
SUFFIXES = ["", " Show the console output.", " Use no STL, only iostream.",
            " Include the expected output as comments."]


def build_vault_cases(rng):
    cases = []
    for family, table in (("cs_vault", VAULT_CPP_CASES), ("asm_vault", VAULT_ASM_CASES)):
        for index, (topic, expected) in enumerate(table):
            prefix = PREFIXES[index % len(PREFIXES)]
            suffix = SUFFIXES[index % len(SUFFIXES)]
            cases.append({
                "id": "%s-%02d" % (family, index),
                "family": family,
                "task": "vault",
                "expected_file": expected,
                "question": (prefix + topic + "." + suffix).strip(),
            })
    return cases


# ---------------------------------------------------------------------------
# running a case
# ---------------------------------------------------------------------------


def run_solver(question, outdir):
    result = subprocess.run(
        [sys.executable, SOLVER, "--out", outdir],
        input=question + "\nEND\n",
        capture_output=True,
        text=True,
        timeout=60,
        cwd=PKG,
    )
    return result.stdout


def newest_answers(folder):
    if not os.path.isdir(folder):
        return []
    return [os.path.join(folder, f) for f in sorted(os.listdir(folder))
            if f.startswith("answer_") and f.endswith(".cpp")]


def compile_and_run(path, workdir):
    binary = os.path.join(workdir, "prog")
    build = subprocess.run([CXX, STD, "-o", binary, path], capture_output=True, text=True)
    if build.returncode != 0:
        return False, "", build.stderr[:400]
    run = subprocess.run([binary], capture_output=True, text=True, timeout=30)
    return True, run.stdout, ""


def parse_printed_path(stdout, marker):
    """Find a line like 'DFS path: A -> B -> C' or 'Shortest path ...: A -> B'."""
    for line in stdout.splitlines():
        if marker.lower() in line.lower() and "->" in line:
            tail = line.split(":", 1)[-1]
            return [part.strip() for part in tail.split("->") if part.strip()]
    return []


def path_is_valid(path, edges, directed, names_to_index):
    """Every consecutive pair must be a real edge, and nodes must not repeat."""
    if not path or len(set(path)) != len(path):
        return False
    index = [names_to_index[name] for name in path]
    edge_set = set()
    for a, b, _w in edges:
        edge_set.add((a, b))
        if not directed:
            edge_set.add((b, a))
    for a, b in zip(index, index[1:]):
        if (a, b) not in edge_set:
            return False
    return True


def check(conditions):
    return conditions


# ---------------------------------------------------------------------------
# rubrics
# ---------------------------------------------------------------------------


def grade_graph_bfs(case, code, stdout, summary):
    items = []

    def item(name, weight, ok, note=""):
        items.append({"item": name, "weight": weight, "ok": bool(ok), "note": note})

    order, dist, parent, adj = ref_bfs(case["edges"], case["directed"], case["nodes"], case["start"])
    names = {int(k): v for k, v in case["names"].items()}
    start_name = names[case["start"]]
    goal_name = names[case["goal"]]

    item("chose BFS, not another algorithm", 3,
         "dijkstra" not in code.lower() and "bfsTraversal" in code)
    item("static-array adjacency list", 1,
         "struct Edge" in code and "struct Loc" in code and "int next;" in code)
    item("queue based traversal", 2,
         "int queue[MAX_NODES]" in code and "front" in code and "rear" in code)
    item("WHITE/GREY/BLACK colouring", 1,
         "WHITE" in code and "GREY" in code and "BLACK" in code and "colour[" in code)
    item("parent[] and distance[] arrays", 1,
         "int parent[MAX_NODES]" in code and "int dist[MAX_NODES]" in code)
    item("BFS traversal order printed", 1, "traversal order" in code.lower())
    item("path reconstruction from parent[]", 1,
         "path[length] = current" in code and "parent[current]" in code)
    item("unreachable destination handled", 1,
         "UNREACHABLE" in code and "INF" in code)
    item("compiles cleanly", 2, case["_compiled"], case["_build_error"])

    reference_hops = dist.get(case["goal"])
    names_to_index = {names[i]: i for i in names}
    printed_path = parse_printed_path(stdout, "Shortest path")
    if reference_hops is None:
        behaviour_ok = "UNREACHABLE" in stdout.upper()
        note = "destination is unreachable in this graph"
    else:
        behaviour_ok = (
            ("Hops   : %d" % reference_hops) in stdout
            and path_is_valid(printed_path, case["edges"], case["directed"], names_to_index)
            and len(printed_path) - 1 == reference_hops
        )
        note = "expected hops %d, got %s" % (reference_hops, printed_path)
    item("program output matches reference BFS", 3, behaviour_ok, note)
    order_ok = case["_bfs_order_starts_right"] and case["_bfs_order_covers_reachable"]
    item("printed traversal order is a real BFS order", 1, order_ok,
         "order: " + " ".join(case.get("_printed_order", [])))

    # every node must end BLACK if it was reached and WHITE if it was not
    table_colours = {}
    for line in stdout.splitlines():
        parts = line.split("\t")
        if len(parts) == 4 and parts[1] in ("WHITE", "GREY", "BLACK"):
            table_colours[parts[0]] = parts[1]
    colours_ok = bool(table_colours)
    for node in case["nodes"]:
        name = names[node]
        expected_colour = "BLACK" if dist.get(node) is not None else "WHITE"
        if table_colours.get(name) != expected_colour:
            colours_ok = False
    item("final colours match reachability", 1, colours_ok, str(table_colours))
    summary_ok = ("Hops   : %d" % reference_hops) in summary if reference_hops is not None else True
    item("console summary matches emitted program", 2, summary_ok)
    return items


def grade_graph_dfs(case, code, stdout, summary):
    items = []

    def item(name, weight, ok, note=""):
        items.append({"item": name, "weight": weight, "ok": bool(ok), "note": note})

    path, _adj = ref_dfs(case["edges"], case["directed"], case["nodes"], case["start"], case["goal"])
    names = {int(k): v for k, v in case["names"].items()}
    item("chose DFS, not another algorithm", 3,
         "dfsFindPath" in code and "bfsTraversal" not in code and "dijkstra" not in code.lower())
    item("static-array adjacency list", 1,
         "struct Edge" in code and "struct Loc" in code)
    item("recursive traversal", 1, "dfsFindPath(" in code and code.count("dfsFindPath") >= 2)
    item("visited / colour marking", 1, "WHITE" in code and "BLACK" in code)
    item("path and hops printed", 1, "Hops" in code)
    item("compiles cleanly", 2, case["_compiled"], case["_build_error"])
    names_to_index = {names[i]: i for i in names}
    printed_path = parse_printed_path(stdout, "DFS path")
    if path:
        # any valid DFS path is accepted - the marker does not require the same
        # neighbour order as our reference implementation
        behaviour_ok = path_is_valid(printed_path, case["edges"], case["directed"],
                                     names_to_index) and printed_path[0] == names[case["start"]]
        item("program output is a valid DFS path", 3, behaviour_ok,
             "printed " + " -> ".join(printed_path))
    else:
        item("program output is a valid DFS path", 3,
             "no route" in stdout.lower() or "unreachable" in stdout.lower())
    return items


def grade_graph_dijkstra(case, code, stdout, summary):
    items = []

    def item(name, weight, ok, note=""):
        items.append({"item": name, "weight": weight, "ok": bool(ok), "note": note})

    dist, parent, _adj = ref_dijkstra(case["edges"], case["directed"], case["nodes"], case["start"])
    names = {int(k): v for k, v in case["names"].items()}
    item("chose Dijkstra (weighted question)", 3, "dijkstra" in code.lower())
    item("adjacency list present", 1, "struct Edge" in code and "struct Loc" in code)
    item("distance array", 1,
         "distance[MAX_NODES]" in code or "dist[MAX_NODES]" in code or "distances[MAX_NODES]" in code)
    item("parent array for path", 1, "parent" in code)
    ingest = dist.get(case["goal"])
    behaviour_ok = False
    if ingest is not None:
        behaviour_ok = any(marker % ingest in stdout for marker in (
            "Total distance = %d", "Distance: %d", "Distance : %d", "distance = %d"))
    else:
        behaviour_ok = "No route" in stdout
    item("prints the distance to every node", 1, "distance " in code and "unreachable" in code)
    item("compiles cleanly", 2, case["_compiled"], case["_build_error"])
    item("printed distance matches reference", 3, behaviour_ok, "expected %s" % ingest)
    return items


def grade_graph_cycle(case, code, stdout, summary):
    items = []

    def item(name, weight, ok, note=""):
        items.append({"item": name, "weight": weight, "ok": bool(ok), "note": note})

    has_cycle = ref_cycle(case["edges"], case["directed"], case["nodes"])
    item("chose cycle detection", 3, "detectCycle" in code)
    item("three colour marking", 1, "WHITE" in code and "GREY" in code and "BLACK" in code)
    item("recursive DFS", 1, code.count("detectCycle") >= 2)
    item("prints the cycle path", 1, "Cycle" in code or "cycle" in code)
    item("compiles cleanly", 2, case["_compiled"], case["_build_error"])
    if has_cycle:
        behaviour_ok = "Cycle" in stdout and "No cycle" not in stdout
    else:
        behaviour_ok = "No cycle" in stdout or "DAG" in stdout
    item("cycle verdict matches reference", 3, behaviour_ok,
         "reference says %s" % ("cycle" if has_cycle else "no cycle"))
    return items


def grade_vault_cpp(case, code, stdout, summary):
    items = []

    def item(name, weight, ok, note=""):
        items.append({"item": name, "weight": weight, "ok": bool(ok), "note": note})

    expected = case["expected_file"]
    spec_mode = "Requirement check:" in stdout
    spec_topic = ""
    for line in stdout.splitlines():
        if line.startswith("Question type : single data structure"):
            spec_topic = line.split("(")[1].split(",")[0].strip()
    topic_files = {
        "stack": ("03_stack_queue_expressions.cpp", "19_stack_applications.cpp"),
        "queue": ("03_stack_queue_expressions.cpp", "20_queue_applications.cpp"),
        "list": ("01_singly_linked_list.cpp", "16_linked_list_advanced.cpp",
                 "33_linked_list_interview.cpp"),
    }
    accepted = expected in stdout or (spec_mode and expected in topic_files.get(spec_topic, ()))
    reference_notes = ""
    for name in os.listdir(case.get("_outdir", ".") or "."):
        if name.startswith("exam_notes_reference_"):
            reference_notes = open(os.path.join(case["_outdir"], name), encoding="utf-8",
                                   errors="ignore").read()
    item("reference notes written for this question", 2,
         spec_mode or "WHAT YOUR OWN QUESTION ADDS" in reference_notes)
    item("top match is the right topic", 4, accepted,
         "spec-built %s" % spec_topic if spec_mode else "expected " + expected)
    path = None
    for candidate in (expected,):
        full = None
        for root, _dirs, files in os.walk(VAULT):
            if candidate in files:
                full = os.path.join(root, candidate)
        path = full
    compiled = False
    error = ""
    if path:
        with tempfile.TemporaryDirectory() as workdir:
            compiled, _out, error = compile_and_run(path, workdir)
    item("answer file compiles", 2, compiled, error)
    text = ""
    if path:
        text = open(path, encoding="utf-8", errors="ignore").read()
    item("KEYWORDS line first", 1, text.startswith("// KEYWORDS:") or text.startswith("; KEYWORDS:"))
    item("course style: system(\"pause\") and NULL", 1,
         'system("pause")' in text and "nullptr" not in text)
    item("no STL containers", 1,
         "std::vector" not in text and "std::map" not in text and "<algorithm>" not in text)
    item("printed to the console", 1, "std::cout" in text)
    return items


def grade_vault_asm(case, code, stdout, summary):
    items = []

    def item(name, weight, ok, note=""):
        items.append({"item": name, "weight": weight, "ok": bool(ok), "note": note})

    expected = case["expected_file"]
    spec_mode = "Requirement check:" in stdout
    spec_topic = ""
    for line in stdout.splitlines():
        if line.startswith("Question type : single data structure"):
            spec_topic = line.split("(")[1].split(",")[0].strip()
    topic_files = {
        "stack": ("03_stack_queue_expressions.cpp", "19_stack_applications.cpp"),
        "queue": ("03_stack_queue_expressions.cpp", "20_queue_applications.cpp"),
        "list": ("01_singly_linked_list.cpp", "16_linked_list_advanced.cpp",
                 "33_linked_list_interview.cpp"),
    }
    accepted = expected in stdout or (spec_mode and expected in topic_files.get(spec_topic, ()))
    reference_notes = ""
    for name in os.listdir(case.get("_outdir", ".") or "."):
        if name.startswith("exam_notes_reference_"):
            reference_notes = open(os.path.join(case["_outdir"], name), encoding="utf-8",
                                   errors="ignore").read()
    item("reference notes written for this question", 2,
         spec_mode or "WHAT YOUR OWN QUESTION ADDS" in reference_notes)
    item("top match is the right topic", 4, accepted,
         "spec-built %s" % spec_topic if spec_mode else "expected " + expected)
    path = None
    for root, _dirs, files in os.walk(VAULT):
        if expected in files:
            path = os.path.join(root, expected)
    text = open(path, encoding="utf-8", errors="ignore").read() if path else ""
    stripped = "\n".join(line.split(";")[0] for line in text.splitlines())
    item("KEYWORDS line first", 1, text.startswith("; KEYWORDS:"))
    item("ORG 100h or .model small", 1,
         "org 100h" in stripped.lower() or ".model small" in stripped.lower())
    item("DOS interrupt and clean exit", 1,
         "int 21h" in stripped.lower() and ("4c00h" in stripped.lower() or "4ch" in stripped.lower()))
    item("expected console output documented", 1, "Expected output" in text)
    labels = set(re.findall(r"^([A-Za-z_.][\w.]*):", stripped, re.M))
    targets = set(re.findall(r"\bj\w+\s+([A-Za-z_.][\w.]*)", stripped, re.I))
    missing = [t for t in targets if t.lower() not in {l.lower() for l in labels}]
    item("no undefined jump labels", 1, not missing, str(missing[:4]))
    return items


def grade_multi(case, code, stdout, summary):
    """Question with two tasks: BFS path and cycle detection. Both files must
    exist, compile, and give the right verdict."""
    items = []

    def item(name, weight, ok, note=""):
        items.append({"item": name, "weight": weight, "ok": bool(ok), "note": note})

    answers = case.get("_answers", [])
    bfs_files = [a for a in answers if "bfs" in a["name"]]
    cycle_files = [a for a in answers if "cycle" in a["name"]]
    item("produced a BFS answer file", 3, bool(bfs_files) and bfs_files[0]["compiled"])
    item("produced a cycle answer file", 3, bool(cycle_files) and cycle_files[0]["compiled"])

    names = {int(k): v for k, v in case["names"].items()}
    names_to_index = {names[i]: i for i in names}
    _order, dist, _parent, _adj = ref_bfs(case["edges"], case["directed"], case["nodes"], case["start"])
    bfs_out = bfs_files[0]["stdout"] if bfs_files else ""
    printed = parse_printed_path(bfs_out, "Shortest path")
    reference_hops = dist.get(case["goal"])
    if reference_hops is None:
        bfs_ok = "UNREACHABLE" in bfs_out.upper()
    else:
        bfs_ok = (("Hops   : %d" % reference_hops) in bfs_out
                  and path_is_valid(printed, case["edges"], case["directed"], names_to_index))
    item("BFS file answers the BFS task", 3, bfs_ok, "hops expected %s" % reference_hops)

    has_cycle = ref_cycle(case["edges"], case["directed"], case["nodes"])
    cycle_out = cycle_files[0]["stdout"] if cycle_files else ""
    cycle_ok = ("No cycle" in cycle_out or "DAG" in cycle_out) if not has_cycle else ("Cycle" in cycle_out)
    item("cycle file gives the right verdict", 3, cycle_ok)
    return items


def grade_spec(case, code, stdout, summary):
    """Grade exactly what the marker graded: over-generation, naming,
    requested operations inside the right class, error handling, demo."""
    items = []

    def item(name, weight, ok, note=""):
        items.append({"item": name, "weight": weight, "ok": bool(ok), "note": note})

    cls = case["class_name"]
    kind = case["spec_kind"]

    # ---- 1. over-generation -------------------------------------------
    classes = re.findall(r'\bclass\s+(\w+)', code)
    item("exactly one class in the answer", 3, len(classes) == 1, str(classes))
    unrelated = []
    if kind == "stack":
        unrelated = [name for name in classes if re.search(r'Queue|List|Tree|Graph', name)]
        for word in ("infix", "postfix", "balanced", "CircularQueue", "LinkedStack"):
            if word.lower() in code.lower():
                unrelated.append(word)
    item("no unrelated implementations dumped in", 3, not unrelated, str(unrelated))
    item("answer is a program, not a reference file", 2, len(code) < 5000,
         "%d characters" % len(code))

    if kind == "bst":
        class_body = code.split("int main")[0]
    # ---- 2. naming -----------------------------------------------------
    item("class named exactly %s" % cls, 3,
         re.search(r'\bclass\s+%s\b' % re.escape(cls), code) is not None, str(classes))
    if kind == "stack":
        item("uses the requested top variable (%s)" % case["top_name"], 1,
             re.search(r'\b%s\b' % re.escape(case["top_name"]), code) is not None)

    if kind == "bst":
        item("no AVL rotations in a BST answer", 2, "rotation" not in code.lower())
        class_body = code.split("int main")[0]
        for operation in ("insert", "search"):
            item("%s() implemented in %s" % (operation, cls), 2,
                 re.search(r'\b%s\s*\(' % operation, class_body) is not None)
        if case.get("full"):
            for operation in ("inorder", "preorder", "postorder", "height"):
                item("%s() present" % operation, 2,
                     re.search(r'\b%s\s*\(' % operation, class_body) is not None)
            item("delete/remove implemented", 2,
                 re.search(r'\b(delete|remove)\w*\s*\(', class_body) is not None)
        else:
            item("inorder() traversal present", 2,
                 re.search(r'\binorder\s*\(', class_body) is not None)
        item("search reports a missing value", 2, "not found" in code)
        item("compiles cleanly", 2, case["_compiled"], case["_build_error"])
        item("running program prints an ordered traversal and both search outcomes", 2,
             "20 30 40 50 60 70 80" in stdout and "not found" in stdout)
        return items

    if kind in ("stack", "queue") and case.get("storage") != "linked":
        item("uses the requested capacity (%d)" % case["capacity"], 2,
             ("CAPACITY = %d" % case["capacity"]) in code)

    # ---- 3. requested operations inside that class ---------------------
    class_body = code.split("int main")[0]
    question_low = case["question"].lower()
    required = {
        "stack": ["push", "pop", "display"],
        "queue": ["enqueue", "dequeue", "display"],
        "list": ["insertAtEnd", "remove", "search", "display"],
    }[kind]
    if kind == "stack" and "peek" in question_low:
        required.append("peek")
    for operation in required:
        item("%s() implemented in %s" % (operation, cls),
             2, re.search(r'\b%s\s*\(' % operation, class_body) is not None)

    # ---- 4. error handling --------------------------------------------
    if kind in ("stack", "queue"):
        item("overflow message printed", 1, "overflow" in code.lower())
        item("underflow message printed", 1, "underflow" in code.lower())
    else:
        item("reports a value that is not in the list", 2, "not found" in code.lower())

    # ---- 5. main demonstrates it --------------------------------------
    main_body = code.split("int main")[-1] if "int main" in code else ""
    item("main() actually calls the operations", 2,
         main_body.count("s.") >= 4, "%d calls" % main_body.count("s."))
    if kind == "stack":
        item("main() demonstrates overflow and underflow", 1,
             "overflow" in main_body.lower() and "underflow" in main_body.lower())

    # ---- 6. compile + run ---------------------------------------------
    item("compiles cleanly", 2, case["_compiled"], case["_build_error"])
    out = stdout.split("=====")[-1] if "=====" in stdout else stdout
    if kind == "stack":
        demo_ok = ("Popped: 30" in stdout or "30 20 10" in stdout) and "Underflow" in stdout
        item("running program shows LIFO order and the error cases", 2, demo_ok)
    elif kind == "queue":
        item("running program shows FIFO order", 2,
             ("Dequeued: 10" in stdout) or ("10 20 30" in stdout))
    else:
        item("running program shows the list and a successful search", 2,
             "->" in stdout and "found" in stdout.lower())

    notes = case.get("_notes", "")
    item("exam notes file written", 2, bool(notes))
    item("notes say what to change, what to delete and how marks are earned", 2,
         all(part in notes for part in ("HOW THE MARKS ARE EARNED",
                                        "IF THE QUESTION CHANGES",
                                        "WHAT TO DELETE", "line ")))
    return items


GRADERS = {
    "graph_bfs": grade_graph_bfs,
    "graph_dfs": grade_graph_dfs,
    "graph_dijkstra": grade_graph_dijkstra,
    "graph_cycle": grade_graph_cycle,
    "cs_vault": grade_vault_cpp,
    "asm_vault": grade_vault_asm,
    "multi": grade_multi,
    "spec": grade_spec,
}


def evaluate(case):
    with tempfile.TemporaryDirectory() as outdir:
        return evaluate_in(case, outdir)


def evaluate_in(case, outdir):
    try:
        stdout = run_solver(case["question"], outdir)
    except Exception as error:  # noqa: BLE001
        return {"id": case["id"], "family": case["family"], "score": 0.0,
                "failures": [{"item": "solver crashed", "note": str(error)}]}

    case["_outdir"] = outdir
    code = ""
    compiled = False
    build_error = ""
    if case["family"].startswith(("graph", "spec")):
        answers = newest_answers(outdir)
        if not answers:
            return {"id": case["id"], "family": case["family"], "score": 0.0,
                    "failures": [{"item": "no answer file produced", "note": stdout[-200:]}]}
        target = None
        for path in answers:
            if case["task"] in os.path.basename(path) or (
                    case["task"] == "bfs" and "bfs" in os.path.basename(path)):
                target = path
                break
        target = target or answers[0]
        code = open(target, encoding="utf-8", errors="ignore").read()
        compiled_outputs = []
        for path in answers:
            workdir = os.path.join(outdir, "build_" + os.path.basename(path)[:-4])
            os.makedirs(workdir, exist_ok=True)
            ok, program_out, program_error = compile_and_run(path, workdir)
            compiled_outputs.append({
                "name": os.path.basename(path),
                "compiled": ok,
                "error": program_error,
                "stdout": program_out,
                "code": open(path, encoding="utf-8", errors="ignore").read(),
            })
        case["_answers"] = compiled_outputs
        chosen = [entry for entry in compiled_outputs if entry["name"] == os.path.basename(target)]
        compiled = chosen[0]["compiled"] if chosen else False
        build_error = chosen[0]["error"] if chosen else ""
        out = chosen[0]["stdout"] if chosen else ""
        case["_compiled"] = compiled
        case["_build_error"] = build_error
        case["_notes"] = ""
        for name in os.listdir(outdir):
            if name.startswith("exam_notes_") and name.endswith(".txt"):
                case["_notes"] = open(os.path.join(outdir, name), encoding="utf-8",
                                      errors="ignore").read()
        if case.get("kind", case["family"]) == "graph_bfs":
            _order, _dist, _parent, _adj = ref_bfs(case["edges"], case["directed"],
                                                  case["nodes"], case["start"])
            case["_unreachable_expected"] = _dist.get(case["goal"]) is None
            printed_order = []
            for line in out.splitlines():
                if "traversal order" in line.lower():
                    printed_order = line.split(":", 1)[1].split()
            case["_printed_order"] = printed_order
            names = {int(k): v for k, v in case["names"].items()}
            case["_bfs_order_starts_right"] = bool(printed_order) and printed_order[0] == names[case["start"]]
            reachable = sum(1 for n in case["nodes"] if _dist.get(n) is not None)
            case["_bfs_order_covers_reachable"] = len(printed_order) == reachable
        stdout = stdout + "\n" + out
    else:
        case["_compiled"] = True
        case["_build_error"] = ""

    items = GRADERS[case.get("kind", case["family"])](case, code, stdout, stdout)
    total = sum(i["weight"] for i in items)
    earned = sum(i["weight"] for i in items if i["ok"])
    score = round(10.0 * earned / total, 2) if total else 0.0
    failures = [{"item": i["item"], "note": i["note"]} for i in items if not i["ok"]]
    return {"id": case["id"], "family": case["family"], "score": score,
            "failures": failures, "items": items}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--family", default=None)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--seed", type=int, default=20261130)
    parser.add_argument("--extra", type=int, default=None,
                        help="randomised cases per generated family")
    args = parser.parse_args()

    rng = random.Random(args.seed)
    families = ["bfs", "dfs", "dijkstra", "cycle"]
    if args.family:
        if args.family in families:
            families = [args.family]
        else:
            families = []
    per_family = 15 if args.quick else 60
    cases = build_graph_cases(per_family, rng, families)
    extra = args.extra if args.extra else (6 if args.quick else 20)
    cases += build_name_cases(extra, rng)
    cases += build_matrix_cases(extra, rng)
    cases += build_multi_cases(max(4, extra // 2), rng)
    cases += build_format_cases(extra, rng)
    cases += build_large_cases(max(6, extra * 3 // 4), rng)
    cases += build_spec_cases(max(9, extra), rng)
    cases += build_vault_cases(rng) + build_paraphrase_cases()
    if args.family:
        cases = [c for c in cases if c["family"] == args.family or c.get("kind") == args.family]

    print("Running %d cases ..." % len(cases))
    results = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for result in pool.map(evaluate, cases):
            results.append(result)

    by_family = {}
    for result in results:
        by_family.setdefault(result["family"], []).append(result)

    print("\n%-14s %5s %6s %6s %6s %6s" % ("family", "n", "mean", "min", ">=7", "==10"))
    for family in sorted(by_family):
        group = by_family[family]
        scores = [r["score"] for r in group]
        good = sum(1 for s in scores if s >= 7.0)
        perfect = sum(1 for s in scores if s >= 9.99)
        print("%-14s %5d %6.2f %6.2f %6d %6d" % (
            family, len(group), sum(scores) / len(scores), min(scores), good, perfect))

    scores = [r["score"] for r in results]
    good = sum(1 for s in scores if s >= 7.0)
    print("\noverall: mean %.2f, min %.2f, cases >= 7/10: %d of %d (%.0f%%)" % (
        sum(scores) / len(scores), min(scores), good, len(scores),
        100.0 * good / len(scores)))

    failing = [r for r in results if r["score"] < 7.0]
    if failing:
        print("\nworst cases:")
        for result in sorted(failing, key=lambda r: r["score"])[:12]:
            print("  %-18s %.2f  %s" % (
                result["id"], result["score"],
                "; ".join(f["item"] for f in result["failures"])[:120]))

    with open(REPORT, "w", encoding="utf-8") as handle:
        json.dump({"results": results}, handle, indent=1)
    print("\nreport written to %s" % REPORT)
    return 0 if not failing else 1


if __name__ == "__main__":
    sys.exit(main())
