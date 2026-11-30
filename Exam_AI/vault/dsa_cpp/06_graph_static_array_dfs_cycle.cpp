// KEYWORDS: directed graph static array adjacency list dfs path hops distance cycle detection color white grey black rawedge
#include <iostream>
#include <string>

const int MAX_NODES = 50;
const int MAX_EDGES = 200;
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

struct RawEdge {
    int from;
    int to;
    int weight;
};

class StaticGraph {
private:
    Edge edges[MAX_EDGES];
    Loc locations[MAX_NODES];
    int edgeCount;
    int nodeCount;
    std::string names[MAX_NODES];
    int color[MAX_NODES];
    int parent[MAX_NODES];
    bool visited[MAX_NODES];
    bool cycleFound;

    void addEdge(int from, int to, int weight) {
        if (edgeCount >= MAX_EDGES) {
            return;
        }
        edges[edgeCount].to = to;
        edges[edgeCount].weight = weight;
        edges[edgeCount].next = locations[from].head;
        locations[from].head = edgeCount;
        edgeCount++;
    }

    void printCyclePath(int endNode, int startNode) {
        int reversePath[MAX_NODES];
        int length = 0;
        int current = endNode;
        while (current != -1 && current != startNode) {
            reversePath[length] = current;
            length++;
            current = parent[current];
        }
        if (current != startNode) {
            std::cout << "No cycle path reconstructed." << std::endl;
            return;
        }
        std::cout << "Cycle detected: " << names[startNode];
        for (int i = length - 1; i >= 0; i--) {
            std::cout << " -> " << names[reversePath[i]];
        }
        std::cout << " -> " << names[startNode] << " (back edge)" << std::endl;
    }

    void detectCycleUtil(int node) {
        color[node] = GREY;
        for (int e = locations[node].head; e != -1; e = edges[e].next) {
            int nextNode = edges[e].to;
            if (color[nextNode] == WHITE) {
                parent[nextNode] = node;
                detectCycleUtil(nextNode);
            } else if (color[nextNode] == GREY) {
                if (!cycleFound) {
                    cycleFound = true;
                    printCyclePath(node, nextNode);
                }
            }
        }
        color[node] = BLACK;
    }

    bool dfsFindPathUtil(int current, int target, int path[], int& pathLength,
                         int& hops, int& distance) {
        visited[current] = true;
        path[pathLength] = current;
        pathLength++;
        if (current == target) {
            hops = pathLength - 1;
            return true;
        }
        for (int e = locations[current].head; e != -1; e = edges[e].next) {
            int nextNode = edges[e].to;
            if (!visited[nextNode]) {
                distance += edges[e].weight;
                if (dfsFindPathUtil(nextNode, target, path, pathLength, hops, distance)) {
                    return true;
                }
                distance -= edges[e].weight;
            }
        }
        pathLength--;
        return false;
    }

public:
    StaticGraph() {
        edgeCount = 0;
        nodeCount = 0;
        cycleFound = false;
        for (int i = 0; i < MAX_NODES; i++) {
            locations[i].head = -1;
            color[i] = WHITE;
            parent[i] = -1;
            visited[i] = false;
        }
    }

    int addCity(const std::string& name) {
        if (nodeCount >= MAX_NODES) {
            return -1;
        }
        names[nodeCount] = name;
        return nodeCount++;
    }

    void buildCity() {
        int a = addCity("Airport");
        int b = addCity("Bypass");
        int c = addCity("Canal Road");
        int d = addCity("Clock Tower");
        int e = addCity("Jhang Road");
        int f = addCity("Sargodha Road");

        addEdge(a, b, 12);
        addEdge(a, c, 8);
        addEdge(b, d, 5);
        addEdge(c, d, 9);
        addEdge(d, e, 4);
        addEdge(e, f, 6);
        addEdge(d, a, 15);
        addEdge(f, d, 10);
    }

    int nodeCountValue() const {
        return nodeCount;
    }

    int edgeCountValue() const {
        return edgeCount;
    }

    std::string nameOf(int node) const {
        return names[node];
    }

    void displayAdjacency() const {
        std::cout << "Static array adjacency list:" << std::endl;
        for (int i = 0; i < nodeCount; i++) {
            std::cout << "  [" << i << "] " << names[i] << " -> ";
            for (int e = locations[i].head; e != -1; e = edges[e].next) {
                std::cout << names[edges[e].to] << "(" << edges[e].weight << ") -> ";
            }
            std::cout << "NULL" << std::endl;
        }
    }

    void dfsFindPath(int start, int target) {
        for (int i = 0; i < MAX_NODES; i++) {
            visited[i] = false;
        }
        int path[MAX_NODES];
        int pathLength = 0;
        int hops = 0;
        int distance = 0;
        if (!dfsFindPathUtil(start, target, path, pathLength, hops, distance)) {
            std::cout << "No path from " << names[start] << " to " << names[target] << std::endl;
            return;
        }
        std::cout << "DFS path found (" << hops << " hops, distance " << distance << "): ";
        for (int i = 0; i < pathLength; i++) {
            std::cout << names[path[i]];
            if (i < pathLength - 1) {
                std::cout << " -> ";
            }
        }
        std::cout << std::endl;
    }

    void detectCycle() {
        for (int i = 0; i < MAX_NODES; i++) {
            color[i] = WHITE;
            parent[i] = -1;
        }
        cycleFound = false;
        for (int i = 0; i < nodeCount; i++) {
            if (color[i] == WHITE) {
                detectCycleUtil(i);
            }
        }
        if (!cycleFound) {
            std::cout << "No cycle detected (graph is a DAG)." << std::endl;
        }
    }

    void printColors() const {
        std::cout << "Colors after DFS: ";
        for (int i = 0; i < nodeCount; i++) {
            std::cout << names[i] << "=";
            if (color[i] == WHITE) {
                std::cout << "WHITE ";
            } else if (color[i] == GREY) {
                std::cout << "GREY ";
            } else {
                std::cout << "BLACK ";
            }
        }
        std::cout << std::endl;
    }
};

int main() {
    StaticGraph city;
    city.buildCity();
    std::cout << "Nodes: " << city.nodeCountValue()
              << ", edges: " << city.edgeCountValue() << std::endl;
    city.displayAdjacency();
    std::cout << std::endl;

    city.dfsFindPath(0, 5);
    city.dfsFindPath(0, 3);
    std::cout << std::endl;

    city.detectCycle();
    city.printColors();

    system("pause");
    return 0;
}
