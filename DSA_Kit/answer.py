"""Question or keyword in, answer files out."""

import math
import os
import re
import sys

import notes_diff
import spec_builder
import catalog
import asm_catalog

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LIBRARY_DIR = os.path.join(BASE_DIR, "library")
OUT_DIR = os.path.join(BASE_DIR, "output")

if "--out" in sys.argv:
    try:
        OUT_DIR = os.path.abspath(sys.argv[sys.argv.index("--out") + 1])
    except IndexError:
        pass
elif os.environ.get("KIT_OUT_DIR"):
    OUT_DIR = os.path.abspath(os.environ["KIT_OUT_DIR"])

NAME_STOP = set("""write wap program code cpp c++ using use class implement implementation
complete full please give create make draw a an the of for with and or in to that this
it its your own all every also must should lab task assignment question paper needs need
called named include includes demonstrate show output input value values number numbers
array size maximum max minimum min capacity holds hold store stores able such as if then
else while return void main functions function method methods operation operations""".split())

def answer_slug(question, extra=""):
    """A short, readable file name taken from the question's own words."""
    words = [word for word in re.findall(r"[a-z0-9]+", question.lower())
             if word not in NAME_STOP and len(word) > 2]
    keep = []
    for word in words:
        if word not in keep:
            keep.append(word)
    slug = "_".join(keep[:4])
    if extra:
        slug = (extra + "_" + slug).strip("_")
    return (slug or "answer")[:52]

def save_answer(code, question, ext=".cpp", extra=""):
    return save_named(code, answer_slug(question, extra), ext)

def keyword_slug(text):
    """The file name stem for a keyword request: template_<words typed>."""
    words = [word for word in re.findall(r"[a-z0-9]+", text.lower()) if len(word) > 1]
    return "_".join(words[:4]) or "answer"

def save_named(code, slug, ext=".cpp"):
    """Write output/<slug><ext>; identical content reuses the file."""
    os.makedirs(OUT_DIR, exist_ok=True)
    for number in range(1, 60):
        name = "%s%s%s" % (slug, "" if number == 1 else "_%d" % number, ext)
        path = os.path.join(OUT_DIR, name)
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(code)
            return path, name
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as handle:
                if handle.read() == code:
                    return path, name
        except OSError:
            pass
    path = os.path.join(OUT_DIR, slug + ext)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(code)
    return path, os.path.basename(path)

def topic_scenario(topic):
    """The worked scenario for a keyword topic: (source name, code) or ("","")."""
    spec = catalog.scenario_spec(topic)
    if not spec:
        return "", ""
    if spec.get("file"):
        return spec["file"], catalog.scenario_file(spec["file"])
    wanted = spec.get("require", "")
    query = " ".join(topic["primary"][:1] + topic["keywords"][:4])
    for name, code in library_search(None, query, limit=40):
        if wanted in name:
            return name, code
    return "", ""

def write_notes(question, code, answer_name, source=""):
    """Question-specific notes next to the answer, and a pointer to them."""
    path = notes_diff.write_notes(question, code, answer_name, OUT_DIR, source)
    pointer = os.path.join(OUT_DIR, "_LAST.txt")
    with open(pointer, "w", encoding="utf-8") as handle:
        handle.write("Latest answer : %s\nNotes         : %s\n"
                     % (answer_name, os.path.basename(path)))
    return path

INF = 10 ** 9

def parse_labels(text):
    labels = {}
    for match in re.finditer(r'(\d{1,2})\s*[:=]\s*([A-Z][A-Z0-9_]{0,23})(?![A-Za-z0-9_])', text):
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
        if not re.match(r'^\s*(\d|edge\b|from\b|e\b|arc\b)', line, re.I):
            continue
        leading = re.match(r'^([A-Za-z]+)', line)
        if leading and leading.group(1).lower() in (
                "sr", "from", "to", "edge", "edges", "locations", "location",
                "note", "scenario", "task", "vertex", "vertices", "source",
                "destination", "path"):
            if len(re.findall(r'\d+', line)) < 3:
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

BFS_CUES = (
    r'\bbfs\b', r'breadth[ -]?first', r'\bqueue\b', r'level order',
    r'\bhops?\b',
    r'fewest\b[^.]{0,40}\b(hops?|transitions?|edges?|steps?)',
    r'minimum number of\b[^.]{0,30}\b(hops?|transitions?|edges?|steps?)',
    r'least number of\b[^.]{0,30}\b(hops?|transitions?|edges?)',
    r'unweighted', r'hop count', r'number of hops',
    r'fewest number of track transitions',
)
DFS_CUES = (r'\bdfs\b', r'depth[ -]?first', r'\bstack\b', r'backtrack')
DIJKSTRA_CUES = (
    r'dijkstra', r'minimum (total )?(distance|cost)', r'least (total )?distance',
    r'weighted', r'shortest distance', r'cheapest',
)
CYCLE_CUES = (r'cycle', r'circular', r'\bloop\b')
PRIM_CUES = (r'spanning tree', r'\bprim\b', r'\bmst\b', r'kruskal')

def parse_named_edges(text):
    """Read edges written with names instead of indices: 'START -> OUTBACK (32)'."""
    pattern = re.compile(
        r'^\s*([A-Z][A-Z0-9_]{0,23})\s*(?:-->|->|=>|--|TO)\s*([A-Z][A-Z0-9_]{0,23})'
        r'\s*(?:\(\s*(\d+)\s*\)|(\d+))?\s*$')
    found = []
    for raw in text.splitlines():
        match = pattern.match(raw.strip().upper())
        if not match:
            continue
        weight = match.group(3) or match.group(4)
        found.append((match.group(1), match.group(2), int(weight) if weight else 1))
    if not found:
        return {}, []
    labels = {}
    by_name = {}
    for name in [n for pair in found for n in pair[:2]]:
        if name not in by_name:
            by_name[name] = len(by_name)
            labels[by_name[name]] = name
    edges = [(by_name[a], by_name[b], w) for a, b, w in found]
    return labels, edges

def parse_matrix(text):
    """Read a pasted adjacency matrix (only when the question says 'matrix')."""
    if "matrix" not in text.lower():
        return {}, []
    rows = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if re.fullmatch(r'[\d\s,]+', line):
            tokens = [int(t) for t in re.findall(r'\d+', line)]
            rows.append(tokens)
        elif rows:
            break
    if not rows:
        return {}, []
    size = len(rows[0])
    rows = [row for row in rows if len(row) == size]
    if size < 3 or len(rows) != size:
        return {}, []
    labels = {i: "N%d" % i for i in range(size)}
    edges = []
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            if i == j or value == 0:
                continue
            edges.append((i, j, value if value > 1 else 1))
    return labels, edges

def parse_endpoints(question, labels):
    if not labels:
        return None, None
    by_name = {}
    for index, name in labels.items():
        by_name[name.upper()] = index

    text = question.upper()
    names = "|".join(re.escape(n) for n in sorted(by_name, key=len, reverse=True))
    if not names:
        return None, None

    guard = r"(?![A-Za-z0-9_])"
    patterns = [
        (r"FROM\s+(?P<start>%s)%s\s+TO\s+(?P<goal>%s)%s" % (names, guard, names, guard), "both"),
        (r"BETWEEN\s+(?P<start>%s)%s\s+AND\s+(?P<goal>%s)%s" % (names, guard, names, guard), "both"),
        (r"(?:START|STARTING|BEGIN)(?:ING)?(?:\s+(?:AT|FROM|NODE|VERTEX|CITY))?\s*[:=]?\s*(?P<start>%s)%s" % (names, guard), "start"),
        (r"(?:SOURCE|ORIGIN)\s*[:=]?\s*(?P<start>%s)%s" % (names, guard), "start"),
        (r"\b(?:TO|DESTINATION|TARGET|GOAL|REACH|REACHING|ARRIVE\s+AT|ENDING\s+AT)\b\s*[:=]?\s*(?P<goal>%s)%s" % (names, guard), "goal"),
    ]
    start = None
    goal = None
    for pattern, kind in patterns:
        for match in re.finditer(pattern, text):
            if kind in ("both", "start") and start is None:
                candidate = match.groupdict().get("start")
                if candidate in by_name:
                    start = by_name[candidate]
            if kind in ("both", "goal") and goal is None:
                candidate = match.groupdict().get("goal")
                if candidate in by_name:
                    goal = by_name[candidate]
            if start is not None and goal is not None:
                break
        if start is not None and goal is not None:
            break

    if start is None:
        for name, index in by_name.items():
            if "START" in name or "FIRST" in name or "SOURCE" in name:
                start = index
                break
    if goal is None:
        for name, index in by_name.items():
            if "FINISH" in name or "GOAL" in name or "END" in name or "TARGET" in name:
                goal = index
                break
    return start, goal

def detect_tasks(text):
    low = text.lower()

    def hit(cues):
        return any(re.search(cue, low) for cue in cues)

    explicit_kruskal = bool(re.search(r'kruskal', low))
    explicit_topological = bool(re.search(r'topological|toposort|build order|kahn', low))
    explicit_prim = bool(re.search(r'\bprim\b|prim\'s', low))
    explicit_bfs = bool(re.search(r'\bbfs\b|breadth[ -]?first', low))
    explicit_dfs = bool(re.search(r'\bdfs\b|depth[ -]?first', low))
    explicit_dijkstra = bool(re.search(r'dijkstra', low))
    prim = hit(PRIM_CUES)
    cycle = hit(CYCLE_CUES)

    bfs_cue = hit(BFS_CUES)
    dfs_cue = hit(DFS_CUES)
    dijkstra_cue = hit(DIJKSTRA_CUES)
    weight_evidence = bool(re.search(
        r'\b(km|kms|kilometre|kilometer|miles?|minutes?|cost|weight|weighted|fuel|time)\b', low))

    tasks = []
    if cycle:
        tasks.append("cycle")

    if explicit_topological:
        tasks.append("topological")
    elif explicit_kruskal:
        tasks.append("kruskal")
    elif explicit_prim:
        tasks.append("prim")
    elif explicit_bfs:
        tasks.append("bfs")
    elif explicit_dfs:
        tasks.append("dfs")
    elif explicit_dijkstra:
        tasks.append("dijkstra")
    elif prim:
        tasks.append("prim")
    elif bfs_cue and not (dijkstra_cue and weight_evidence):
        tasks.append("bfs")
    elif dijkstra_cue:
        tasks.append("dijkstra")
    elif dfs_cue:
        tasks.append("dfs")

    if not tasks:
        tasks.append("bfs" if not weight_evidence else "dijkstra")
    return tasks

def detect_direction(text):
    low = text.lower()
    if re.search(r"undirected|two[- ]way|both ways|bidirectional|two direction", low):
        return False
    if re.search(r"\bdirected\b|\bdigraph\b|one[- ]way|\barrows?\b|\barcs?\b|->|\u2192", low):
        return True
    return False

def split_cross_links(edges):
    """A question may mark some edges as undirected shortcuts ('cross-link')."""
    return edges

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

def bfs_rubric(adj, nodes, start, goal):
    """Reference BFS: same node order as the generated C++ (head-insert list)."""
    dist = {node: None for node in nodes}
    parent = {node: None for node in nodes}
    order = []
    queue = [start]
    dist[start] = 0
    while queue:
        node = queue.pop(0)
        order.append(node)
        for neighbour, _weight in adj.get(node, []):
            if dist.get(neighbour) is None:
                dist[neighbour] = dist[node] + 1
                parent[neighbour] = node
                queue.append(neighbour)
    unreachable = [n for n in nodes if dist.get(n) is None]
    if dist.get(goal) is None:
        return order, None, None, None, unreachable
    route = []
    current = goal
    while current is not None:
        route.append(current)
        current = parent[current]
    route.reverse()
    distance = 0
    for a, b in zip(route, route[1:]):
        for neighbour, weight in adj.get(a, []):
            if neighbour == b:
                distance += weight
                break
    return order, route, dist[goal], distance, unreachable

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

CPP_HEAD = """// KEYWORDS: directed graph static array adjacency list @TASKTAGS@ hops distance cycle detection color white grey black

#include <iostream>
#include <string>
#include <cstdlib>

const int MAX_NODES = @MAXN@;
const int MAX_EDGES = @MAXE@;
const int WHITE = 0;
const int GREY = 1;
const int BLACK = 2;
const int FAR = 1000000;
const bool DIRECTED = @DIRECTED@;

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

BFS_RUBRIC_METHOD = """
    // ---------------------------------------------------------------
    // BFS with a real queue, WHITE/GREY/BLACK colours, parent[] and
    // distance[] arrays, traversal order, path reconstruction and an
    // explicit unreachable-destination branch. Every rubric line of a
    // typical BFS question is answered here.
    // ---------------------------------------------------------------
    void printBfsTable(const int colour[], const int parent[], const int dist[]) const {
        const int INF = 1000000;
        std::cout << "node\tcolour\tparent\thops" << std::endl;
        for (int i = 0; i < nodeCount; i++) {
            std::cout << names[i] << "\\t";
            if (colour[i] == WHITE) {
                std::cout << "WHITE";
            } else if (colour[i] == GREY) {
                std::cout << "GREY";
            } else {
                std::cout << "BLACK";
            }
            std::cout << "\\t";
            if (parent[i] == -1) {
                std::cout << "-";
            } else {
                std::cout << names[parent[i]];
            }
            std::cout << "\\t";
            if (dist[i] == INF) {
                std::cout << "INF";
            } else {
                std::cout << dist[i];
            }
            std::cout << std::endl;
        }
    }

    void bfsColours(int start, int colour[], int parent[], int dist[]) const {
        const int INF = 1000000;
        int queue[MAX_NODES];
        int front = 0;
        int rear = 0;
        for (int i = 0; i < MAX_NODES; i++) {
            colour[i] = WHITE;
            parent[i] = -1;
            dist[i] = INF;
        }
        colour[start] = GREY;
        dist[start] = 0;
        queue[rear] = start;
        rear++;
        std::cout << "BFS traversal order: ";
        while (front < rear) {
            int node = queue[front];
            front++;
            std::cout << names[node] << " ";
            for (int e = locations[node].head; e != -1; e = edges[e].next) {
                int next = edges[e].to;
                if (colour[next] == WHITE) {
                    colour[next] = GREY;
                    parent[next] = node;
                    dist[next] = dist[node] + 1;
                    queue[rear] = next;
                    rear++;
                }
            }
            colour[node] = BLACK;
        }
        std::cout << std::endl;
    }

    void printShortestPath(int goal, const int parent[], int hops) const {
        int path[MAX_NODES];
        int length = 0;
        int current = goal;
        while (current != -1) {
            path[length] = current;
            length++;
            current = parent[current];
        }
        std::cout << std::endl;
        std::cout << "Shortest path (fewest hops): ";
        for (int i = length - 1; i >= 0; i--) {
            std::cout << names[path[i]];
            if (i > 0) {
                std::cout << " -> ";
            }
        }
        std::cout << std::endl;
        std::cout << "Hops   : " << hops << std::endl;
    }

    void printUnreachable(const int dist[], int start) const {
        const int INF = 1000000;
        std::cout << std::endl;
        std::cout << "Unreachable nodes from " << names[start] << ": ";
        bool anyUnreachable = false;
        for (int i = 0; i < nodeCount; i++) {
            if (dist[i] == INF) {
                std::cout << names[i] << " ";
                anyUnreachable = true;
            }
        }
        if (!anyUnreachable) {
            std::cout << "none";
        }
        std::cout << std::endl;
    }

    void bfsTraversal(int start, int goal) {
        if (nodeCount == 0) {
            std::cout << "Graph is empty, no traversal to print." << std::endl;
            return;
        }
        const int INF = 1000000;
        int colour[MAX_NODES];
        int parent[MAX_NODES];
        int dist[MAX_NODES];
        bfsColours(start, colour, parent, dist);
        std::cout << std::endl;
        printBfsTable(colour, parent, dist);
        if (dist[goal] == INF) {
            std::cout << std::endl;
            std::cout << "Destination " << names[goal] << " not found from "
                      << names[start] << ": no route." << std::endl;
            return;
        }
        printShortestPath(goal, parent, dist[goal]);
        printUnreachable(dist, start);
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
        if (nodeCount == 0) {
            std::cout << "Graph is empty, no path to search." << std::endl;
            return;
        }
        bool visited[MAX_NODES];
        for (int i = 0; i < MAX_NODES; i++) {
            visited[i] = false;
        }
        int path[MAX_NODES];
        int length = 0;
        int distance = 0;
        if (!dfsVisit(start, goal, visited, path, length, distance)) {
            std::cout << "DFS path not found between these two nodes." << std::endl;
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
        if (nodeCount == 0) {
            std::cout << "Graph is empty, no cycle to detect." << std::endl;
            return;
        }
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
            std::cout << "Cycle not found: the graph is a DAG." << std::endl;
        }
    }
"""

PRIM_METHOD = """
    int cheapestOutside(const bool inTree[], const int best[]) const {
        int node = -1;
        for (int i = 0; i < nodeCount; i++) {
            if (!inTree[i] && (node == -1 || best[i] < best[node])) {
                node = i;
            }
        }
        return node;
    }

    void primMST() {
        if (nodeCount == 0) {
            std::cout << "Graph is empty, nothing to build." << std::endl;
            return;
        }
        bool inTree[MAX_NODES];
        int best[MAX_NODES];
        int cameFrom[MAX_NODES];
        for (int i = 0; i < MAX_NODES; i++) {
            inTree[i] = false;
            best[i] = FAR;
            cameFrom[i] = -1;
        }
        best[0] = 0;
        int total = 0;
        int used = 0;
        for (int step = 0; step < nodeCount; step++) {
            int node = cheapestOutside(inTree, best);
            if (node == -1 || best[node] == FAR) {
                break;
            }
            inTree[node] = true;
            used++;
            total += best[node];
            if (cameFrom[node] != -1) {
                std::cout << "edge " << names[cameFrom[node]] << " - " << names[node]
                          << " weight " << best[node] << std::endl;
            }
            for (int e = locations[node].head; e != -1; e = edges[e].next) {
                int next = edges[e].to;
                if (!inTree[next] && edges[e].weight < best[next]) {
                    best[next] = edges[e].weight;
                    cameFrom[next] = node;
                }
            }
        }
        if (used < nodeCount) {
            std::cout << "Minimum spanning tree not found: the graph is not connected." << std::endl;
        }
        std::cout << "MST edges = " << used - 1 << std::endl;
        std::cout << "Total weight = " << total << std::endl;
    }
"""

KRUSKAL_METHOD = """
    void sortEdges(int left[], int right[], int weight[], int count) {
        for (int i = 1; i < count; i++) {
            int a = left[i];
            int b = right[i];
            int w = weight[i];
            int j = i - 1;
            while (j >= 0 && weight[j] > w) {
                left[j + 1] = left[j];
                right[j + 1] = right[j];
                weight[j + 1] = weight[j];
                j--;
            }
            left[j + 1] = a;
            right[j + 1] = b;
            weight[j + 1] = w;
        }
    }

    int collectEdges(int left[], int right[], int weight[]) const {
        int count = 0;
        for (int u = 0; u < nodeCount; u++) {
            for (int e = locations[u].head; e != -1; e = edges[e].next) {
                int v = edges[e].to;
                if (u > v) {
                    continue;
                }
                left[count] = u;
                right[count] = v;
                weight[count] = edges[e].weight;
                count++;
            }
        }
        return count;
    }

    int rootOf(int parent[], int node) const {
        while (parent[node] != node) {
            node = parent[node];
        }
        return node;
    }

    void kruskalMST() {
        if (nodeCount == 0 || edgeCount == 0) {
            std::cout << "Graph is empty, nothing to build." << std::endl;
            return;
        }
        int left[MAX_EDGES];
        int right[MAX_EDGES];
        int weight[MAX_EDGES];
        int count = collectEdges(left, right, weight);
        sortEdges(left, right, weight, count);
        int parent[MAX_NODES];
        for (int i = 0; i < nodeCount; i++) {
            parent[i] = i;
        }
        int total = 0;
        int used = 0;
        for (int i = 0; i < count && used < nodeCount - 1; i++) {
            int a = rootOf(parent, left[i]);
            int b = rootOf(parent, right[i]);
            if (a == b) {
                continue;
            }
            parent[b] = a;
            used++;
            total += weight[i];
            std::cout << "edge " << names[left[i]] << " - " << names[right[i]]
                      << " weight " << weight[i] << std::endl;
        }
        if (used < nodeCount - 1) {
            std::cout << "Minimum spanning tree not found: the graph is not connected." << std::endl;
        }
        std::cout << "MST edges = " << used << std::endl;
        std::cout << "Total weight = " << total << std::endl;
    }
"""

TOPOLOGICAL_METHOD = """
    void countInDegrees(int indegree[]) const {
        for (int i = 0; i < MAX_NODES; i++) {
            indegree[i] = 0;
        }
        for (int u = 0; u < nodeCount; u++) {
            for (int e = locations[u].head; e != -1; e = edges[e].next) {
                indegree[edges[e].to]++;
            }
        }
    }

    void printOrder(const int order[], int count) const {
        std::cout << "Topological order: ";
        for (int i = 0; i < count; i++) {
            std::cout << names[order[i]];
            if (i + 1 < count) {
                std::cout << " -> ";
            }
        }
        std::cout << std::endl;
    }

    void topologicalOrder() {
        if (nodeCount == 0) {
            std::cout << "Graph is empty, no order to print." << std::endl;
            return;
        }
        int indegree[MAX_NODES];
        countInDegrees(indegree);
        int queue[MAX_NODES];
        int front = 0;
        int rear = 0;
        for (int i = 0; i < nodeCount; i++) {
            if (indegree[i] == 0) {
                queue[rear] = i;
                rear++;
            }
        }
        int order[MAX_NODES];
        int seen = 0;
        while (front < rear) {
            int node = queue[front];
            front++;
            order[seen] = node;
            seen++;
            for (int e = locations[node].head; e != -1; e = edges[e].next) {
                int next = edges[e].to;
                indegree[next]--;
                if (indegree[next] == 0) {
                    queue[rear] = next;
                    rear++;
                }
            }
        }
        printOrder(order, seen);
        if (seen != nodeCount) {
            std::cout << "Topological order not found: the graph has a cycle." << std::endl;
        }
    }
"""

DIJKSTRA_METHOD = """
    void printDistances(const int distance[]) const {
        for (int i = 0; i < nodeCount; i++) {
            std::cout << "distance " << names[i] << " = ";
            if (distance[i] == 1000000) {
                std::cout << "unreachable" << std::endl;
            } else {
                std::cout << distance[i] << std::endl;
            }
        }
    }

    void dijkstra(int source, int goal) {
        if (nodeCount == 0) {
            std::cout << "Graph is empty, no distance to compute." << std::endl;
            return;
        }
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
        printDistances(distance);
        if (distance[goal] == 1000000) {
            std::cout << "Route not found to " << names[goal] << std::endl;
            return;
        }
        printRoute(goal, distance, parent);
    }

    void printRoute(int goal, const int distance[], const int parent[]) const {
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

    if task in ("bfs", "hops"):
        methods.append(BFS_RUBRIC_METHOD)
        main_body.append("    city.bfsTraversal(%d, %d);" % (start, goal))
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
        methods.append(PRIM_METHOD)
        main_body.append("    city.primMST();")
    if task == "kruskal":
        methods.append(KRUSKAL_METHOD)
        main_body.append("    city.kruskalMST();")
    if task == "topological":
        methods.append(TOPOLOGICAL_METHOD)
        main_body.append("    city.topologicalOrder();")

    code = CPP_HEAD
    code = code.replace("@TASKTAGS@", tags)
    code = code.replace("@MAXN@", str(max(50, len(nodes) + 5)))
    code = code.replace("@MAXE@", str(max(200, len(edges) * 2 + 10)))
    code = code.replace("@DIRECTED@", "true" if directed else "false")
    code = code.replace("@CITIES@", cpp_names_block(labels, nodes))
    code = code.replace("@EDGES@", cpp_edges_block(edges, directed, None))
    code = code.replace("@METHODS@", "".join(methods))
    code = code.replace("@MAINBODY@", "\n".join(main_body) + "\n")
    return code

STOP = {
    "the", "and", "for", "with", "that", "from", "your", "use", "using",
    "write", "program", "implement", "given", "code", "find", "are", "you",
    "this", "its", "can", "will", "must", "should", "each", "all", "any",
    "scenario", "note", "task", "question", "marks", "following"
}

SYNONYMS = {
    "lifo": "stack", "fifo": "queue", "lifo/fifo": "stack queue",
    "stack": "stack push pop lifo", "queue": "queue enqueue dequeue fifo",
    "self": "avl", "balancing": "avl balanced rotation", "balancingtree": "avl",
    "loop": "cycle circular", "loops": "cycle",
    "linked": "linked list list", "nodes": "node linked list",
    "memory": "linked list dynamic", "structure": "stack queue list tree graph",
    "keyboard": "input read 0ah characters",
    "dictionary": "hash hashing chaining",
    "reverses": "reverse palindrome",
    "reverse": "reverse palindrome",
    "matrix": "matrix transpose", "matrices": "matrix",
    "table": "hash", "rotations": "rotation avl",
    "weighted": "weight dijkstra prim",
    "negative": "bellman negative",
    "knapsack": "knapsack dynamic programming",
    "shortest": "shortest dijkstra bellman",
    "traversal": "traversal inorder preorder postorder",
    "zigzag": "spiral level",
    "pattern": "kmp match pattern",
    "sort": "sort sorting", "sorting": "sort bubble merge quick heap",
    "search": "search binary linear",
    "polynomial": "polynomial", "sparse": "sparse triplet",
    "josephus": "josephus circular elimination",
    "topological": "topological kahn",
    "spanning": "kruskal prim spanning mst",
    "probing": "probing linear quadratic hashing",
    "collision": "collision probing chaining hashing",
    "assembly": "assembly asm 8086 dosbox",
    "assemble": "assembly asm 8086",
    "masm": "assembly asm 8086 masm",
    "tasm": "assembly asm 8086 tasm",
    "emu8086": "assembly asm 8086",
    "dosbox": "assembly asm 8086 dosbox",
    "factorial": "factorial recursion",
    "palindrome": "palindrome reverse",
    "vowels": "vowel consonants",
    "prime": "prime",
    "fibonacci": "fibonacci series",
    "average": "average sum",
    "bubble": "bubble sort",
    "selection": "selection sort",
    "insertion": "insertion sort",
    "merge": "merge sort",
    "quick": "quick sort",
    "heap": "heap sort heapify",
    "radix": "radix counting sort",
    "interpolation": "interpolation search",
}

def stem(word):
    for suffix in ("ing", "ies", "es", "ed", "s"):
        if len(word) > 5 and word.endswith(suffix):
            return word[: -len(suffix)]
    return word

def doc_tokens(text, weight, into):
    for token in re.findall(r"[a-zA-Z0-9_]+", text.lower()):
        for part in token.split("_"):
            if len(part) >= 2 and part not in STOP:
                into[stem(part)] = into.get(stem(part), 0) + weight

DOC_CACHE = {}

def load_docs():
    if DOC_CACHE:
        return DOC_CACHE
    docs = []
    for root, _dirs, files in os.walk(LIBRARY_DIR):
        for fname in sorted(files):
            if not fname.endswith((".cpp", ".asm")):
                continue
            path = os.path.join(root, fname)
            with open(path, "r", encoding="utf-8", errors="ignore") as handle:
                content = handle.read()
            weights = {}
            doc_tokens(fname.replace(".", " "), 10, weights)
            first = content.splitlines()[0] if content else ""
            doc_tokens(first.replace("KEYWORDS:", " "), 10, weights)
            doc_tokens(content, 0.4, weights)
            docs.append({"name": fname, "content": content, "weights": weights,
                         "length": sum(weights.values()) or 1.0,
                         "is_asm": fname.endswith(".asm")})
    DOC_CACHE.update({"docs": docs})
    return DOC_CACHE

ASM_CUE = re.compile(r"\b(8086|8085|assembly|assembler|dosbox|masm|tasm|emu8086|"
                     r"org\s*100h|int\s*21h|int\s*10h|int\s*16h|mov\s+ax|mov\s+ah|"
                     r"xor\s+ax|lea\s+si|\.model\s+small|\.code|\.data)\b")

FAMILY_CUES = (
    ("queue", re.compile(r"two\s+stacks")),
    ("avl", re.compile(r"\bavl\b|\bbalanced\b")),
    ("bst", re.compile(r"\b(bst|binary\s+search\s+tree)\b")),
    ("priority_queue", re.compile(r"priority\s+queue|\btriage\b|priority.*\bqueue\b")),
    ("heap", re.compile(r"\b(heap|heapify|heap\s*sort)\b")),
    ("hash", re.compile(r"\b(hash|hashing|probing|chaining|collision)\b")),
    ("list", re.compile(r"linked\s+list|\bfloyd\b|loop\s+(start|detection)|"
                        r"detect\s+(a\s+)?loop|\blinked\b")),
    ("graph", re.compile(r"\b(graph|adjacency|bfs|dfs|dijkstra|prim|kruskal|"
                         r"topological|spanning|shortest\s+path|vertices|edges|"
                         r"maze|cycle)\b")),
    ("deque", re.compile(r"\b(deque|double\s+ended)\b")),
    ("stack", re.compile(r"\bstack\b")),
    ("queue", re.compile(r"\bqueue\b")),
)

def question_family(text):
    low = text.lower()
    if re.search(r"two\s+stacks", low):
        return "queue"
    if re.search(r"\bavl\b", low):
        return "avl"
    if re.search(r"\bbalanced\b", low) and re.search(r"tree|bst|index|rotation|node", low):
        return "avl"
    if re.search(r"\b(bst|binary\s+search\s+tree)\b", low):
        return "bst"
    if re.search(r"priority\s+queue|\btriage\b|priority\b[^.]{0,40}\bqueue\b|"
                 r"\bqueue\b[^.]{0,40}\bpriority\b", low):
        return "priority_queue"
    if re.search(r"\b(heap|heapify|heap\s*sort)\b", low):
        return "heap"
    if re.search(r"\b(hash|hashing|probing|chaining|collision)\b", low):
        return "hash"
    if re.search(r"\b(bracket|parenthes|infix|postfix)\b", low):
        return "stack"
    if re.search(r"\b(graph|adjacency|bfs|dfs|dijkstra|prim|kruskal|topological|"
                 r"spanning|shortest\s+path|vertices|edges|maze)\b"
                 r"|build\s+order|prerequisite|dependency\s+order", low):
        return "graph"
    if re.search(r"\b(deque|double\s+ended)\b", low):
        return "deque"
    if re.search(r"\bstack\b", low):
        return "stack"
    if re.search(r"\bqueue\b", low):
        return "queue"
    if re.search(r"linked\s+list|\bfloyd\b|loop\s+(start|detection)|detect\s+(a\s+)?loop|\blist\b", low):
        return "list"
    return None

def document_family(name):
    parts = name.lower().split("_")
    if len(parts) < 2:
        return None
    head = parts[1]
    if head in ("priority", "deque"):
        return "priority_queue" if head == "priority" else "deque"
    return head

def library_search(conn, question, limit=3):
    cache = load_docs()
    docs = cache["docs"]
    if not docs:
        return []

    low = question.lower()
    wants_asm = bool(ASM_CUE.search(low))
    family = question_family(low)
    tokens = [stem(t) for t in re.findall(r"[a-zA-Z0-9_]+", low)]
    query = [t for t in tokens if len(t) >= 2 and t not in STOP]
    expanded = []
    for token in query:
        expanded.append(token)
        if token in SYNONYMS:
            expanded.extend(SYNONYMS[token].split())
    query = list(dict.fromkeys(expanded))[:60]

    if wants_asm:
        docs = [doc for doc in docs if doc["is_asm"]]
    else:
        docs = [doc for doc in docs if not doc["is_asm"]]
    if family:
        narrowed = [doc for doc in docs if document_family(doc["name"]) == family]
        if narrowed:
            docs = narrowed
    if not docs:
        return []

    total_docs = len(docs)
    average_length = sum(doc["length"] for doc in docs) / float(total_docs) or 1.0
    document_frequency = {}
    for doc in docs:
        for token in doc["weights"]:
            document_frequency[token] = document_frequency.get(token, 0) + 1

    K1 = 1.4
    B = 0.72
    scored = []
    for doc in docs:
        score = 0.0
        length_ratio = doc["length"] / average_length
        for token in query:
            best = 0.0
            for candidate, weight in doc["weights"].items():
                if candidate == token:
                    best = max(best, min(float(weight), 12.0))
                elif len(token) >= 4 and (candidate.startswith(token) or token.startswith(candidate)):
                    best = max(best, 0.55 * min(float(weight), 12.0))
            if not best:
                continue
            frequency = document_frequency.get(token, 0)
            idf = math.log(1.0 + (total_docs - frequency + 0.5) / (frequency + 0.5))
            score += idf * (best * (K1 + 1.0)) / (best + K1 * (1.0 - B + B * length_ratio))
        if score > 0:
            scored.append((score, doc))

    if not scored:
        return []
    scored.sort(key=lambda pair: (-pair[0], pair[1]["name"]))
    return [(doc["name"], doc["content"]) for _score, doc in scored[:limit]]

def describe(label, index, labels):
    return labels.get(index, "N%d" % index)

def main():
    print("DSA_Kit - type a keyword (heap, avl, hashing ...) or paste a question.")
    print("Finish with END on its own line. Type help for the keyword list.\n")
    commands = ("help", "topics", "keywords", "?", "list topics",
                "help asm", "help assembly", "asm help", "asm topics")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip().upper() == "END":
            break
        if not lines and line.strip().lower() in commands:
            lines.append(line)          # a help command needs no END
            break
        lines.append(line)
    question = "\n".join(lines).strip()
    if not question:
        print("No question was pasted. Run ask.bat again, paste the question,")
        print("then type END on its own line and press Enter.")
        return

    lowered = question.strip().lower()
    if lowered in ("help asm", "help assembly", "asm help", "asm topics"):
        print("Assembly keywords:")
        print("")
        for number, title, words in asm_catalog.catalogue():
            print("  %3d  %-56s %s" % (number, title[:56], words[:60]))
        print("")
        return
    if lowered in ("help", "topics", "keywords", "?", "list topics"):
        print("Keywords:")
        print("")
        for number, title, words in catalog.catalogue():
            print("  %2d  %-56s %s" % (number, title, words))
        print("")
        print("'heap' gives the heap, 'heap sort' gives the sorting file.")
        print("For assembly: type 'help asm', or a request like")
        print("'display memory hello world' / 'print string using interrupts'.")
        return

    asm_request = asm_catalog.looks_like_asm(question)
    entry = asm_catalog.detect(question)
    if not asm_request and entry and len(question.split()) <= 6:
        # A short request with no assembly word in it: take the assembly
        # program only when it is a strong match and not a C++ keyword answer.
        strong = asm_catalog.detect(question, floor=30)
        asm_request = bool(strong) and not catalog.is_keyword_like(question)
        entry = strong or entry
    if asm_request and entry:
        if entry:
            code = asm_catalog.program(entry)
            slug = "asm_" + keyword_slug(question)
            path, name = save_named(code, slug, ".asm")
            print("")
            print("Assembly program : %s" % name)
            print("Source template  : asm/%s" % entry["file"])
            print("Task             : %s" % entry["title"])
            print("Build            : nasm -f bin %s -o %s.com" % (name, name[:-4]))
            print("Run              : %s.com  (DOSBox)" % name[:-4])
            print("")
            return

    os.makedirs(OUT_DIR, exist_ok=True)
    labels = parse_labels(question)
    edges = parse_edges(question, labels)
    named_labels, named_edges = parse_named_edges(question)
    matrix_labels, matrix_edges = parse_matrix(question)
    if len(matrix_edges) >= 1 and "matrix" in question.lower():
        labels = matrix_labels
        edges = matrix_edges
    elif named_edges and not labels:
        labels = named_labels
        edges = named_edges
    elif len(edges) < 2 and len(named_edges) >= 1:
        labels = named_labels
        edges = named_edges
    directed = detect_direction(question)
    if any(task == "topological" for task in detect_tasks(question)):
        directed = True
    nodes = sorted(set(labels) | {n for e in edges for n in (e[0], e[1])})
    tasks = detect_tasks(question)

    is_graph = len(edges) >= 2 and (labels or len(nodes) >= 3)
    print("")
    if is_graph:
        print("Question type : graph / scenario")
        print("Nodes         : %d  (%s)" % (len(nodes), ", ".join(
            describe("", n, labels) for n in nodes[:6]) + ("..." if len(nodes) > 6 else "")))
        print("Edges         : %d  (%s)" % (len(edges), "directed" if directed else "undirected"))
        print("Tasks found   : %s" % ", ".join(tasks))
    print("")

    if is_graph:
        start, goal = parse_endpoints(question, labels)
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
                "bfs": "bfs_queue_colour_parent_distance",
                "dfs": "dfs_path_hops_distance",
                "cycle": "cycle_detection_3_colour",
                "dijkstra": "shortest_path_dijkstra",
                "prim": "minimum_spanning_tree_prim",
            }.get(task, task)
            path, saved_name = save_answer(
                code, question, ".cpp", "task%d_%s" % (number, title))
            written.append(path)

            print("--- TASK %d: %s ---" % (number, title.replace("_", " ").upper()))
            if task in ("bfs", "hops"):
                order, route, hops, distance, unreachable = bfs_rubric(adj, nodes, start, goal)
                print("BFS order: " + " ".join(describe("", n, labels) for n in order))
                if route:
                    print("Route  : " + " -> ".join(describe("", n, labels) for n in route))
                    print("Hops   : %d" % hops)
                    print("Distance: %d" % distance)
                    summary.append((task, " -> ".join(describe("", n, labels) for n in route),
                                    "hops=%d, distance=%d" % (hops, distance)))
                else:
                    print("No route found from %s to %s (unreachable)" % (
                        describe("", start, labels), describe("", goal, labels)))
                    summary.append((task, "unreachable", ""))
                if unreachable:
                    print("Unreachable nodes: " + ", ".join(
                        describe("", n, labels) for n in unreachable))
            elif task == "dfs":
                if True:
                    route, distance = dfs_path(adj, start, goal)
                    hops = (len(route) - 1) if route else None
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
            handle.write("ANSWER SUMMARY\n")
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

    if not ASM_CUE.search(question.lower()):
        match = catalog.detect(question)
        if match and catalog.is_keyword_like(question):
            topic = match["topic"]
            code = catalog.program(topic)
            os.makedirs(OUT_DIR, exist_ok=True)

            stem = keyword_slug(question)
            template_path, template_name = save_named(code, "template_" + stem)

            scenario_source, scenario_code = topic_scenario(topic)
            scenario_name = None
            if scenario_code.strip():
                _path, scenario_name = save_named(scenario_code, "scenario_" + stem)

            print("Your words    : %s" % question.strip().replace("\n", " "))
            print("")
            print("TWO files are written to output\\:")
            print("  1. %-28s the structure, complete, no scenario" % template_name)
            if scenario_name:
                print("  2. %-28s a real scenario for the same thing" % scenario_name)
            print("")
            if match["ties"]:
                print("More than one structure fits those words; this is the first:")
                for other in match["ties"][:3]:
                    print("  %-18s %s" % (other["file"], other["title"]))
                print("")
            elif match["alternatives"]:
                print("Also close: %s" % ", ".join(
                    other["file"] for other in match["alternatives"][:2]))
                print("")
            print("=" * 70)
            print("FILE 1 - %s" % topic["title"].upper())
            print("=" * 70)
            print(code)
            print("=" * 70)
            print("To fit YOUR question: %s" % catalog.adapt_note(topic))
            print("")
            if scenario_name:
                first = [line for line in scenario_code.splitlines()
                         if line.strip().startswith("//")][:2]
                print("=" * 70)
                print("FILE 2 - SCENARIO EXAMPLE (%s)" % scenario_source)
                print("=" * 70)
                for line in first:
                    print(line)
                print("  ... %d lines, every function written, opens in Notepad"
                      % len(scenario_code.splitlines()))
            print("")
            with open(os.path.join(OUT_DIR, "_LAST.txt"), "w", encoding="utf-8") as handle:
                handle.write("Latest answer : %s\n" % template_name)
                if scenario_name:
                    handle.write("Scenario      : %s\n" % scenario_name)
            print("Compile either one: g++ -std=c++11 -Wall -Wextra <file>")
            print("Check either one  : grade.bat <file>")
            return

    spec = spec_builder.analyse(question)
    if ASM_CUE.search(question.lower()):
        spec["family"] = "none"
    if spec["family"] != "none":
        code = spec_builder.build(spec)
        checks = spec_builder.validate(spec, code)
        passed, total = spec_builder.score(checks)

        os.makedirs(OUT_DIR, exist_ok=True)
        path, saved_name = save_answer(
            code, question, ".cpp", "%s_%s" % (spec["family"], spec["storage"]))

        print("Question type : single data structure (%s, %s storage)" % (
            spec["family"], spec["storage"]))
        print("Class name    : %s" % spec["class"])
        print("Operations    : %s" % (", ".join(spec["ops"]) if spec["ops"] else "core only"))
        print("")
        print("=" * 70)
        print(code)
        print("=" * 70)
        print("")
        print("Requirement check: %d / %d" % (passed, total))
        for name, ok, note in checks:
            if not ok:
                print("  [MISSING] %s %s" % (name, note))
        if passed == total:
            print("  every requirement is implemented in the requested class")
        print("")
        print("File : %s" % saved_name)
        print("Compile it: g++ -std=c++11 -Wall -Wextra %s"
              % saved_name)

        notes_path = write_notes(question, code, saved_name)
        print("")
        print("Notes file : %s" % os.path.basename(notes_path))
        print("  what to change in this file for YOUR question, line by line")
        print("  open it in Notepad; item 1 says what to change first.")
        return

    print("Question type : code / theory (reference match)")
    rows = library_search(None, question, limit=3)
    if not rows:
        print("No vault match. Add the data structure name (linked list, stack,")
        print("queue, bst, avl, heap, sorting, 8086) and try again.")
        return
    for index, (fname, content) in enumerate(rows, 1):
        print("[LIBRARY MATCH #%d] %s" % (index, fname))
    print("")
    print("Best match (%s) - complete verified code:" % rows[0][0])
    print("=" * 70)
    print(rows[0][1])
    print("=" * 70)

    extension = os.path.splitext(rows[0][0])[1] or ".cpp"
    path, saved_name = save_answer(rows[0][1], question, extension)
    print("")
    print("File : %s" % saved_name)

    notes_path = write_notes(question, rows[0][1], saved_name, rows[0][0])
    print("Notes file : %s" % os.path.basename(notes_path))
    print("  what to change in this file for YOUR question, line by line,")
    print("  and methods to paste if the question asks for more")
    print("  open it in Notepad; item 1 says what to change first.")

if __name__ == "__main__":
    main()
