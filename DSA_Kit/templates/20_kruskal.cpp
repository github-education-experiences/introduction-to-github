// TEMPLATE: Kruskal minimum spanning tree with disjoint set union
// Keywords: kruskal, mst, disjoint set, union find, edge list, cycle avoid
// No scenario: complete class plus main() sorting edges and building the tree.
#include <iostream>
using namespace std;

const int MAX_EDGES = 200;

struct Edge {
    int from;
    int to;
    int weight;
};

class KruskalGraph {
private:
    Edge edges[MAX_EDGES];
    int edgeCount;
    int nodes;
    int parent[100];
    int rankOf[100];

    void makeSets() { for (int i = 0; i < nodes; i++) { parent[i] = i; rankOf[i] = 0; } }

    int findRoot(int node) {
        while (parent[node] != node) { parent[node] = parent[parent[node]]; node = parent[node]; }
        return node;
    }

    bool unionSets(int first, int second) {
        int rootA = findRoot(first);
        int rootB = findRoot(second);
        if (rootA == rootB) return false;              // same set -> would make a cycle
        if (rankOf[rootA] < rankOf[rootB]) parent[rootA] = rootB;
        else if (rankOf[rootA] > rankOf[rootB]) parent[rootB] = rootA;
        else { parent[rootB] = rootA; rankOf[rootA]++; }
        return true;
    }

    void sortEdges() {                                  // simple insertion sort
        for (int i = 1; i < edgeCount; i++) {
            Edge key = edges[i];
            int j = i - 1;
            while (j >= 0 && edges[j].weight > key.weight) { edges[j + 1] = edges[j]; j--; }
            edges[j + 1] = key;
        }
    }

public:
    KruskalGraph(int total) { nodes = total; edgeCount = 0; }

    void addEdge(int from, int to, int weight) {
        if (from < 0 || to < 0 || from >= nodes || to >= nodes) {
            cout << "edge " << from << " - " << to << " : node not found" << endl;
            return;
        }
        if (edgeCount >= MAX_EDGES) return;
        edges[edgeCount].from = from;
        edges[edgeCount].to = to;
        edges[edgeCount].weight = weight;
        edgeCount++;
    }

    int kruskal() {
        if (edgeCount == 0) { cout << "edge list is empty, no tree to build" << endl; return 0; }
        for (int i = 0; i < edgeCount; i++)
            for (int j = i + 1; j < edgeCount; j++)
                if (edges[j].weight < edges[i].weight) {
                    Edge hold = edges[i]; edges[i] = edges[j]; edges[j] = hold;
                }
        makeSets();
        int total = 0;
        int chosen = 0;
        cout << "edges chosen by Kruskal:" << endl;
        for (int i = 0; i < edgeCount && chosen < nodes - 1; i++) {
            if (!unionSets(edges[i].from, edges[i].to)) {
                cout << "  skip " << edges[i].from << " - " << edges[i].to
                     << " (w) " << edges[i].weight << " cycle" << endl;
                continue;
            }
            cout << "  " << edges[i].from << " - " << edges[i].to
                 << "  weight " << edges[i].weight << endl;
            total += edges[i].weight;
            chosen++;
        }
        cout << "total weight: " << total << endl;
        return total;
    }
};

int main() {
    KruskalGraph graph(6);
    graph.addEdge(0, 1, 6);
    graph.addEdge(0, 2, 1);
    graph.addEdge(0, 3, 5);
    graph.addEdge(1, 2, 5);
    graph.addEdge(1, 4, 3);
    graph.addEdge(2, 3, 5);
    graph.addEdge(2, 4, 6);
    graph.addEdge(2, 5, 4);
    graph.addEdge(3, 5, 2);
    graph.addEdge(4, 5, 6);
    graph.kruskal();
    system("pause");
    return 0;
}
