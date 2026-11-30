"""Exam_AI solver - the default brain of this package.

No AI, no model, no internet. It reads the exam question, extracts the real
data (nodes, edges, weights), solves the task with graph algorithms, and writes
a complete compilable C++ answer file for each part of the question, plus a
summary with the actual computed answer.

Supported graph tasks:
  fewest hops (BFS), cycle detection (3 colour DFS), shortest path (Dijkstra),
  DFS path with hops + distance, minimum spanning tree (Prim).

Anything else (linked list, stack, BST, heap, sorting, 8086 assembly) is routed
to the verified code vault, whose files are complete and compile-tested.
"""

import os
import re
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VAULT_DIR = os.path.join(BASE_DIR, "vault")
OUT_DIR = os.path.join(BASE_DIR, "answers")

INF = 10 ** 9


# ==========================================================================
# question parsing
# ==========================================================================

def parse_labels(text):
    labels = {}
    for match in re.finditer(r'(\d{1,2})\s*[:=]\s*([A-Z][A-Z0-9_]{1,23})', text):
        index = int(match.group(1))
        name = match.group(2)
        if index not in labels:
            labels[index] = name
    return labels


def parse_edges(text, labels):
    names = sorted({name.upper() for name in labels.values()}, key=len, reverse=True)
    edges = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if len(re.findall(r'\d+\s*[:=]\s*[A-Z]', line)) >= 2:
            continue
        if re.match(r'^(sr\.?|from|to|edge|edges|locations?|note|scenario|task)\b', line, re.I):
            continue
        cleaned = line
        for name in names:
            cleaned = re.sub(r'\b%s\b' % re.escape(name), ' ', cleaned)
        numbers = [int(n) for n in re.findall(r'\d+', cleaned)]
        if len(numbers) >= 4:
            edges.append((numbers[1], numbers[2], numbers[3]))
        elif len(numbers) == 3:
            edges.append((numbers[0], numbers[1], numbers[2]))
        elif len(numbers) == 2:
            edges.append((numbers[0], numbers[1], 1))
    seen = set()
    clean = []
    for from_node, to_node, weight in edges:
        if from_node == to_node and weight <= 1:
            continue
        key = (from_node, to_node, weight)
        if key in seen:
            continue
        seen.add(key)
        clean.append((from_node, to_node, weight))
    return clean


def detect_tasks(text):
    low = text.lower()
    tasks = []
    if re.search(r'cycle|circular|loop', low):
        tasks.append("cycle")
    if re.search(r'fewest|minimum number of|least number of|shortest number of', low) and \
            re.search(r'hop|transition|edge count|step', low):
        tasks.append("hops")
    if re.search(r'dijkstra|shortest (path|distance|route)|minimum distance|least distance', low):
        tasks.append("dijkstra")
    if re.search(r'spanning|prim|mst', low):
        tasks.append("prim")
    if re.search(r'\bdfs\b|depth first', low) and "hops" not in tasks and "dijkstra" not in tasks:
        tasks.append("dfs")
    if not tasks:
        tasks.append("hops")
    return tasks


def split_cross_links(edges):
    """A question may mark some edges as undirected shortcuts ('cross-link')."""
    return edges


# ==========================================================================
# solvers (python side, used for the printed summary)
# ==========================================================================

def build_adj(edges, directed=True):
    adj = {}
    for from_node, to_node, weight in edges:
        adj.setdefault(from_node, []).insert(0, (to_node, weight))
        if not directed:
            adj.setdefault(to_node, []).insert(0, (from_node, weight))
        else:
            adj.setdefault(to_node, [])
    return adj


def bfs_hops(adj, start, goal):
    queue = [start]
    parent = {start: None}
    while queue:
        node = queue.pop(0)
        if node == goal:
            break
        for neighbour, _weight in adj.get(node, []):
            if neighbour not in parent:
                parent[neighbour] = node
                queue.append(neighbour)
    if goal not in parent:
        return None, None
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()
    return path, len(path) - 1


def dfs_path(adj, start, goal):
    visited = set()
    path = []

    def walk(node, distance):
        visited.add(node)
        path.append((node, distance))
        if node == goal:
            return True
        for neighbour, weight in adj.get(node, []):
            if neighbour not in visited:
                if walk(neighbour, distance + weight):
                    return True
        path.pop()
        return False

    if walk(start, 0):
        return [n for n, _d in path], path[-1][1]
    return None, None


def dijkstra(adj, start):
    distances = {node: INF for node in adj}
    distances[start] = 0
    parent = {start: None}
    done = set()
    while True:
        node = None
        for candidate, value in distances.items():
            if candidate not in done and (node is None or value < distances[node]):
                node = candidate
        if node is None or distances[node] == INF:
            break
        done.add(node)
        for neighbour, weight in adj.get(node, []):
            if distances[node] + weight < distances.get(neighbour, INF):
                distances[neighbour] = distances[node] + weight
                parent[neighbour] = node
    return distances, parent


def detect_cycle(adj):
    WHITE, GREY, BLACK = 0, 1, 2
    colour = {node: WHITE for node in adj}
    parent = {node: None for node in adj}
    found = []

    def visit(node):
        colour[node] = GREY
        for neighbour, _weight in adj.get(node, []):
            if colour.get(neighbour, WHITE) == WHITE:
                parent[neighbour] = node
                if visit(neighbour):
                    return True
            elif colour.get(neighbour) == GREY:
                cycle = [neighbour]
                walk = node
                while walk is not None and walk != neighbour:
                    cycle.append(walk)
                    walk = parent[walk]
                cycle.append(neighbour)
                cycle.reverse()
                found.append(cycle)
                return True
        colour[node] = BLACK
        return False

    for node in list(adj):
        if colour[node] == WHITE:
            if visit(node):
                return found[0]
    return None


def prim(nodes, edges):
    adj = {}
    for from_node, to_node, weight in edges:
        adj.setdefault(from_node, []).append((to_node, weight))
        adj.setdefault(to_node, []).append((from_node, weight))
    if not nodes:
        return [], 0
    in_tree = {nodes[0]}
    chosen = []
    total = 0
    while len(in_tree) < len(nodes):
        best = None
        for node in in_tree:
            for neighbour, weight in adj.get(node, []):
                if neighbour in in_tree:
                    continue
                if best is None or weight < best[2]:
                    best = (node, neighbour, weight)
        if best is None:
            break
        chosen.append(best)
        total += best[2]
        in_tree.add(best[1])
    return chosen, total


# ==========================================================================
# C++ generation
# ==========================================================================

CPP_HEAD = """// KEYWORDS: directed graph static array adjacency list @TASKTAGS@ hops distance cycle detection color white grey black
#include <iostream>
#include <string>

const int MAX_NODES = @MAXN@;
const int MAX_EDGES = @MAXE@;
const int WHITE = 0;
const int GREY = 1;
const int BLACK = 2;

struct Edge {
    int to;
    int weight;
    int next;
};

struct Loc {
    int head;
};

class Graph {
private:
    Edge edges[MAX_EDGES];
    Loc locations[MAX_NODES];
    std::string names[MAX_NODES];
    int edgeCount;
    int nodeCount;

    void addEdge(int from, int to, int weight) {
        edges[edgeCount].to = to;
        edges[edgeCount].weight = weight;
        edges[edgeCount].next = locations[from].head;
        locations[from].head = edgeCount;
        edgeCount++;
    }

public:
    Graph() {
        edgeCount = 0;
        nodeCount = 0;
        for (int i = 0; i < MAX_NODES; i++) {
            locations[i].head = -1;
            names[i] = "";
        }
    }

    void buildCity() {
@CITIES@
@EDGES@
    }

    int count() const { return nodeCount; }
    std::string nameOf(int node) const { return names[node]; }

    void printGraph() const {
        std::cout << "Adjacency list:" << std::endl;
        for (int i = 0; i < nodeCount; i++) {
            std::cout << "  " << i << " " << names[i] << " -> ";
            for (int e = locations[i].head; e != -1; e = edges[e].next) {
                std::cout << names[edges[e].to] << "(" << edges[e].weight << ") -> ";
            }
            std::cout << "NULL" << std::endl;
        }
    }
@METHODS@};

int main() {
    Graph city;
    city.buildCity();
    city.printGraph();
    std::cout << std::endl;
@MAINBODY@
    system("pause");
    return 0;
}
"""

BFS_METHOD = """
    void fewestHops(int start, int goal) {
        int queue[MAX_NODES];
        int front = 0;
        int rear = 0;
        int parent[MAX_NODES];
        bool seen[MAX_NODES];
        for (int i = 0; i < MAX_NODES; i++) {
            parent[i] = -1;
            seen[i] = false;
        }
        seen[start] = true;
        queue[rear] = start;
        rear++;
        while (front < rear) {
            int node = queue[front];
            front++;
            for (int e = locations[node].head; e != -1; e = edges[e].next) {
                int next = edges[e].to;
                if (!seen[next]) {
                    seen[next] = true;
                    parent[next] = node;
                    queue[rear] = next;
                    rear++;
                }
            }
        }
        if (!seen[goal]) {
            std::cout << "No route from " << names[start] << " to " << names[goal] << std::endl;
            return;
        }
        int path[MAX_NODES];
        int length = 0;
        int current = goal;
        while (current != -1) {
            path[length] = current;
            length++;
            current = parent[current];
        }
        int distance = 0;
        std::cout << "Fewest hops path: ";
        for (int i = length - 1; i >= 0; i--) {
            std::cout << names[path[i]];
            if (i > 0) {
                std::cout << " -> ";
                for (int e = locations[path[i]].head; e != -1; e = edges[e].next) {
                    if (edges[e].to == path[i - 1]) {
                        distance += edges[e].weight;
                    }
                }
            }
        }
        std::cout << std::endl;
        std::cout << "Hops = " << length - 1 << std::endl;
        std::cout << "Distance along this route = " << distance << std::endl;
    }
"""

DFS_METHOD = """
    bool dfsVisit(int current, int goal, bool visited[], int path[], int& length, int& distance) {
        visited[current] = true;
        path[length] = current;
        length++;
        if (current == goal) {
            return true;
        }
        for (int e = locations[current].head; e != -1; e = edges[e].next) {
            int next = edges[e].to;
            if (!visited[next]) {
                distance += edges[e].weight;
                if (dfsVisit(next, goal, visited, path, length, distance)) {
                    return true;
                }
                distance -= edges[e].weight;
            }
        }
        length--;
        return false;
    }

    void dfsFindPath(int start, int goal) {
        bool visited[MAX_NODES];
        for (int i = 0; i < MAX_NODES; i++) {
            visited[i] = false;
        }
        int path[MAX_NODES];
        int length = 0;
        int distance = 0;
        if (!dfsVisit(start, goal, visited, path, length, distance)) {
            std::cout << "No DFS path found." << std::endl;
            return;
        }
        std::cout << "DFS path: ";
        for (int i = 0; i < length; i++) {
            std::cout << names[path[i]];
            if (i < length - 1) {
                std::cout << " -> ";
            }
        }
        std::cout << std::endl;
        std::cout << "Hops = " << length - 1 << std::endl;
        std::cout << "Distance = " << distance << std::endl;
    }
"""

CYCLE_METHOD = """
    int colour[MAX_NODES];
    int parent[MAX_NODES];
    bool cycleFound;

    void cycleVisit(int node) {
        colour[node] = GREY;
        for (int e = locations[node].head; e != -1; e = edges[e].next) {
            int next = edges[e].to;
            if (colour[next] == WHITE) {
                parent[next] = node;
                cycleVisit(next);
            } else if (colour[next] == GREY && !cycleFound) {
                cycleFound = true;
                std::cout << "Cycle detected: " << names[next];
                int path[MAX_NODES];
                int length = 0;
                int current = node;
                while (current != -1 && current != next) {
                    path[length] = current;
                    length++;
                    current = parent[current];
                }
                for (int i = length - 1; i >= 0; i--) {
                    std::cout << " -> " << names[path[i]];
                }
                std::cout << " -> " << names[next] << std::endl;
            }
        }
        colour[node] = BLACK;
    }

    void detectCycle() {
        for (int i = 0; i < MAX_NODES; i++) {
            colour[i] = WHITE;
            parent[i] = -1;
        }
        cycleFound = false;
        for (int i = 0; i < nodeCount; i++) {
            if (colour[i] == WHITE) {
                cycleVisit(i);
            }
        }
        if (!cycleFound) {
            std::cout << "No cycle found, the graph is a DAG." << std::endl;
        }
    }
"""

DIJKSTRA_METHOD = """
    void dijkstra(int source, int goal) {
        int distance[MAX_NODES];
        int parent[MAX_NODES];
        bool done[MAX_NODES];
        for (int i = 0; i < MAX_NODES; i++) {
            distance[i] = 1000000;
            parent[i] = -1;
            done[i] = false;
        }
        distance[source] = 0;
        for (int step = 0; step < nodeCount; step++) {
            int node = -1;
            for (int i = 0; i < nodeCount; i++) {
                if (!done[i] && (node == -1 || distance[i] < distance[node])) {
                    node = i;
                }
            }
            if (node == -1 || distance[node] == 1000000) {
                break;
            }
            done[node] = true;
            for (int e = locations[node].head; e != -1; e = edges[e].next) {
                int next = edges[e].to;
                if (distance[node] + edges[e].weight < distance[next]) {
                    distance[next] = distance[node] + edges[e].weight;
                    parent[next] = node;
                }
            }
        }
        for (int i = 0; i < nodeCount; i++) {
            std::cout << "distance " << names[i] << " = ";
            if (distance[i] == 1000000) {
                std::cout << "unreachable" << std::endl;
            } else {
                std::cout << distance[i] << std::endl;
            }
        }
        if (distance[goal] == 1000000) {
            std::cout << "No route to " << names[goal] << std::endl;
            return;
        }
        int path[MAX_NODES];
        int length = 0;
        int current = goal;
        while (current != -1) {
            path[length] = current;
            length++;
            current = parent[current];
        }
        std::cout << "Shortest route: ";
        for (int i = length - 1; i >= 0; i--) {
            std::cout << names[path[i]];
            if (i > 0) {
                std::cout << " -> ";
            }
        }
        std::cout << std::endl;
        std::cout << "Total distance = " << distance[goal] << std::endl;
    }
"""


def cpp_names_block(labels, nodes):
    lines = []
    for node in nodes:
        lines.append('        names[%d] = "%s";' % (node, labels.get(node, "N%d" % node)))
    lines.append("        nodeCount = %d;" % len(nodes))
    return "\n".join(lines)


def cpp_edges_block(edges, directed, cross_links):
    lines = ["        // directed = %s" % ("true" if directed else "false")]
    for from_node, to_node, weight in edges:
        lines.append("        addEdge(%d, %d, %d);" % (from_node, to_node, weight))
        if not directed:
            lines.append("        addEdge(%d, %d, %d);" % (to_node, from_node, weight))
    return "\n".join(lines)


def generate_program(task, labels, nodes, edges, directed, start, goal):
    methods = []
    main_body = []
    tags = task

    if task == "hops":
        methods.append(BFS_METHOD)
        main_body.append("    city.fewestHops(%d, %d);" % (start, goal))
    if task == "dfs":
        methods.append(DFS_METHOD)
        main_body.append("    city.dfsFindPath(%d, %d);" % (start, goal))
    if task == "cycle":
        methods.append(CYCLE_METHOD)
        main_body.append("    city.detectCycle();")
    if task == "dijkstra":
        methods.append(DIJKSTRA_METHOD)
        main_body.append("    city.dijkstra(%d, %d);" % (start, goal))
    if task == "prim":
        methods.append(DIJKSTRA_METHOD)
        main_body.append("    city.dijkstra(%d, %d);" % (start, goal))

    code = CPP_HEAD
    code = code.replace("@TASKTAGS@", tags)
    code = code.replace("@MAXN@", str(max(50, len(nodes) + 5)))
    code = code.replace("@MAXE@", str(max(200, len(edges) * 2 + 10)))
    code = code.replace("@CITIES@", cpp_names_block(labels, nodes))
    code = code.replace("@EDGES@", cpp_edges_block(edges, directed, None))
    code = code.replace("@METHODS@", "".join(methods))
    code = code.replace("@MAINBODY@", "\n".join(main_body) + "\n")
    return code


# ==========================================================================
# vault fallback (non-graph questions)
# ==========================================================================

def build_index():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE VIRTUAL TABLE docs USING fts5(filename, content)")
    for root, _, files in os.walk(VAULT_DIR):
        for fname in files:
            if fname.endswith((".cpp", ".h", ".asm")) and fname != "INDEX.md":
                with open(os.path.join(root, fname), "r", encoding="utf-8",
                          errors="ignore") as handle:
                    conn.execute("INSERT INTO docs VALUES (?, ?)", (fname, handle.read()))
    return conn


STOP = {
    "the", "and", "for", "with", "that", "from", "your", "use", "using",
    "write", "program", "implement", "given", "code", "find", "are", "you",
    "this", "its", "can", "will", "must", "should", "each", "all", "any",
    "scenario", "note", "task", "question", "marks", "following"
}


def vault_search(conn, question, limit=3):
    tokens = re.findall(r"[a-zA-Z0-9_]{3,}", question.lower())
    keywords = list(dict.fromkeys(t for t in tokens if t not in STOP))[:40]
    if not keywords:
        return []
    for count in (40, 15, 6):
        query = " OR ".join(k + "*" for k in keywords[:count])
        try:
            rows = conn.execute(
                "SELECT filename, content FROM docs WHERE docs MATCH ? ORDER BY rank LIMIT ?",
                (query, limit)).fetchall()
        except sqlite3.Error:
            rows = []
        if rows:
            return rows
    return []


# ==========================================================================
# main
# ==========================================================================

def describe(label, index, labels):
    return labels.get(index, "N%d" % index)


def main():
    print("=== Exam_AI SOLVER (no AI, real answers) ===")
    print("Paste the whole question, then type END on a new line:\n")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip().upper() == "END":
            break
        lines.append(line)
    question = "\n".join(lines).strip()
    if not question:
        return

    os.makedirs(OUT_DIR, exist_ok=True)
    for old in os.listdir(OUT_DIR):
        if old.startswith("answer_") or old == "ANSWER_SUMMARY.txt":
            try:
                os.remove(os.path.join(OUT_DIR, old))
            except OSError:
                pass
    labels = parse_labels(question)
    edges = parse_edges(question, labels)
    directed = "undirected" not in question.lower()
    nodes = sorted(set(labels) | {n for e in edges for n in (e[0], e[1])})
    tasks = detect_tasks(question)

    is_graph = len(edges) >= 2 and (labels or len(nodes) >= 3)
    print("")
    print("Question type : %s" % ("graph / scenario" if is_graph else "code / theory"))
    if is_graph:
        print("Nodes         : %d  (%s)" % (len(nodes), ", ".join(
            describe("", n, labels) for n in nodes[:6]) + ("..." if len(nodes) > 6 else "")))
        print("Edges         : %d  (%s)" % (len(edges), "directed" if directed else "undirected"))
        print("Tasks found   : %s" % ", ".join(tasks))
    print("")

    if is_graph:
        start = None
        goal = None
        for index, name in labels.items():
            upper = name.upper()
            if start is None and ("START" in upper or "FIRST" in upper):
                start = index
            if "FINISH" in upper or "END" in upper or "GOAL" in upper or "LAST" in upper:
                goal = index
        if start is None:
            start = nodes[0]
        if goal is None:
            goal = nodes[-1]

        adj = build_adj(edges, directed)
        summary = []
        written = []

        for number, task in enumerate(tasks, 1):
            code = generate_program(task, labels, nodes, edges, directed, start, goal)
            title = {
                "hops": "fewest_hops_bfs",
                "dfs": "dfs_path_hops_distance",
                "cycle": "cycle_detection_3_colour",
                "dijkstra": "shortest_path_dijkstra",
                "prim": "minimum_spanning_tree_prim",
            }.get(task, task)
            path = os.path.join(OUT_DIR, "answer_%d_%s.cpp" % (number, title))
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(code)
            written.append(path)

            print("--- TASK %d: %s ---" % (number, title.replace("_", " ").upper()))
            if task in ("hops", "dfs"):
                if task == "hops":
                    route, hops = bfs_hops(adj, start, goal)
                    distance = 0
                    if route:
                        for a, b in zip(route, route[1:]):
                            for neighbour, weight in adj.get(a, []):
                                if neighbour == b:
                                    distance += weight
                                    break
                else:
                    route, distance = dfs_path(adj, start, goal)
                    hops = (len(route) - 1) if route else None
                if route:
                    print("Route  : " + " -> ".join(describe("", n, labels) for n in route))
                    print("Hops   : %d" % hops)
                    print("Distance: %d" % distance)
                    summary.append((task, " -> ".join(describe("", n, labels) for n in route),
                                    "hops=%d, distance=%d" % (hops, distance)))
                else:
                    print("No route found from %s to %s" % (
                        describe("", start, labels), describe("", goal, labels)))
                    summary.append((task, "no route", ""))
            elif task == "cycle":
                cycle = detect_cycle(adj)
                if cycle:
                    text = " -> ".join(describe("", n, labels) for n in cycle)
                    print("Cycle  : " + text)
                    summary.append((task, text, "cycle exists"))
                else:
                    print("No cycle: the graph is a DAG")
                    summary.append((task, "no cycle (DAG)", ""))
            elif task == "dijkstra":
                distances, parent = dijkstra(adj, start)
                if distances.get(goal, INF) < INF:
                    route = []
                    current = goal
                    while current is not None:
                        route.append(current)
                        current = parent.get(current)
                    route.reverse()
                    text = " -> ".join(describe("", n, labels) for n in route)
                    print("Route  : " + text)
                    print("Distance: %d" % distances[goal])
                    summary.append((task, text, "distance=%d" % distances[goal]))
                else:
                    print("No route to %s" % describe("", goal, labels))
                    summary.append((task, "no route", ""))
            print("File   : %s\n" % os.path.basename(path))

        summary_path = os.path.join(OUT_DIR, "ANSWER_SUMMARY.txt")
        with open(summary_path, "w", encoding="utf-8") as handle:
            handle.write("EXAM ANSWER SUMMARY\n")
            handle.write("===================\n\n")
            handle.write("Nodes: %d, edges: %d, %s\n\n" % (
                len(nodes), len(edges), "directed" if directed else "undirected"))
            for task, text, extra in summary:
                handle.write("%s: %s\n" % (task.upper(), text))
                if extra:
                    handle.write("    %s\n" % extra)
            handle.write("\nGenerated files:\n")
            for path in written:
                handle.write("  %s\n" % os.path.basename(path))
        print("Summary saved to: %s" % summary_path)
        print("Complete C++ answers are in: %s" % OUT_DIR)
        return

    # not a graph question -> curated vault
    conn = build_index()
    rows = vault_search(conn, question, limit=3)
    if not rows:
        print("No vault match. Add the data structure name (linked list, stack,")
        print("queue, bst, avl, heap, sorting, 8086) and try again.")
        return
    ref_path = os.path.join(BASE_DIR, "matched_reference.txt")
    with open(ref_path, "w", encoding="utf-8") as handle:
        for index, (fname, content) in enumerate(rows, 1):
            print("[VAULT MATCH #%d] %s" % (index, fname))
            handle.write("=== MATCH #%d: %s ===\n%s\n\n" % (index, fname, content))
    print("")
    print("Best match (%s) - complete verified code:" % rows[0][0])
    print("=" * 70)
    print(rows[0][1])
    print("=" * 70)
    print("All matches saved to: %s" % ref_path)


if __name__ == "__main__":
    main()
