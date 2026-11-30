// KEYWORDS: kruskal minimum spanning tree mst union find disjoint set path compression edge sorting weighted undirected graph
#include <iostream>
#include <string>

const int MAX_EDGES = 100;
const int MAX_VERTICES = 20;

struct Edge {
    int from;
    int to;
    int weight;
};

class DisjointSet {
private:
    int parent[MAX_VERTICES];
    int rank[MAX_VERTICES];

public:
    DisjointSet(int count) {
        for (int i = 0; i < MAX_VERTICES; i++) {
            parent[i] = i;
            rank[i] = 0;
        }
    }

    int find(int vertex) {
        if (parent[vertex] != vertex) {
            parent[vertex] = find(parent[vertex]);
        }
        return parent[vertex];
    }

    bool unite(int first, int second) {
        int rootFirst = find(first);
        int rootSecond = find(second);
        if (rootFirst == rootSecond) {
            return false;
        }
        if (rank[rootFirst] < rank[rootSecond]) {
            parent[rootFirst] = rootSecond;
        } else if (rank[rootFirst] > rank[rootSecond]) {
            parent[rootSecond] = rootFirst;
        } else {
            parent[rootSecond] = rootFirst;
            rank[rootFirst]++;
        }
        return true;
    }
};

class KruskalGraph {
private:
    Edge edges[MAX_EDGES];
    int edgeCount;
    int vertexCount;

    void sortEdges() {
        for (int i = 0; i < edgeCount - 1; i++) {
            for (int j = 0; j < edgeCount - 1 - i; j++) {
                if (edges[j].weight > edges[j + 1].weight) {
                    Edge temporary = edges[j];
                    edges[j] = edges[j + 1];
                    edges[j + 1] = temporary;
                }
            }
        }
    }

public:
    KruskalGraph(int vertices) {
        vertexCount = vertices;
        edgeCount = 0;
    }

    void addEdge(int from, int to, int weight) {
        if (edgeCount >= MAX_EDGES) {
            return;
        }
        edges[edgeCount].from = from;
        edges[edgeCount].to = to;
        edges[edgeCount].weight = weight;
        edgeCount++;
    }

    void displayEdges() const {
        std::cout << "Edges sorted for Kruskal:" << std::endl;
        for (int i = 0; i < edgeCount; i++) {
            std::cout << "  " << edges[i].from << " - " << edges[i].to
                      << "  weight " << edges[i].weight << std::endl;
        }
    }

    int minimumSpanningTree() {
        sortEdges();
        DisjointSet sets(vertexCount);
        int chosen = 0;
        int total = 0;
        std::cout << "Kruskal MST edges:" << std::endl;
        for (int i = 0; i < edgeCount && chosen < vertexCount - 1; i++) {
            if (sets.unite(edges[i].from, edges[i].to)) {
                std::cout << "  " << edges[i].from << " - " << edges[i].to
                          << "  weight " << edges[i].weight << std::endl;
                total += edges[i].weight;
                chosen++;
            } else {
                std::cout << "  skipped " << edges[i].from << " - " << edges[i].to
                          << " (would form a cycle)" << std::endl;
            }
        }
        if (chosen < vertexCount - 1) {
            std::cout << "Graph is not connected, no spanning tree exists." << std::endl;
        }
        return total;
    }
};

int main() {
    KruskalGraph graph(6);
    graph.addEdge(0, 1, 4);
    graph.addEdge(0, 2, 4);
    graph.addEdge(1, 2, 2);
    graph.addEdge(1, 3, 5);
    graph.addEdge(2, 3, 5);
    graph.addEdge(2, 4, 9);
    graph.addEdge(3, 4, 4);
    graph.addEdge(3, 5, 3);
    graph.addEdge(4, 5, 8);

    graph.displayEdges();
    std::cout << std::endl;
    int total = graph.minimumSpanningTree();
    std::cout << "Total MST weight: " << total << std::endl;

    system("pause");
    return 0;
}
