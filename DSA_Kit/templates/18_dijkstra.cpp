// TEMPLATE: Dijkstra shortest path (weighted graph, adjacency matrix)
// Keywords: dijkstra, shortest path, weighted graph, distance, parent, path
// No scenario: complete class plus main() printing distance and path to every node.
#include <iostream>
using namespace std;

const int MAX_NODES = 20;
const int INF = 1000000;

class WeightedGraph {
private:
    int matrix[MAX_NODES][MAX_NODES];
    int nodes;

public:
    WeightedGraph(int total) {
        nodes = total;
        for (int i = 0; i < MAX_NODES; i++)
            for (int j = 0; j < MAX_NODES; j++) matrix[i][j] = 0;
    }

    void addEdge(int from, int to, int weight, bool directed = false) {
        if (from < 0 || to < 0 || from >= nodes || to >= nodes) return;
        matrix[from][to] = weight;
        if (!directed) matrix[to][from] = weight;
    }

    void display() const {
        if (nodes == 0) { cout << "graph is empty" << endl; return; }
        for (int i = 0; i < nodes; i++) {
            cout << i << " : ";
            for (int j = 0; j < nodes; j++)
                if (matrix[i][j]) cout << j << "(w" << matrix[i][j] << ") ";
            cout << endl;
        }
    }

    void dijkstra(int source) const {
        if (source < 0 || source >= nodes) {
            cout << "source node " << source << " not found in this graph" << endl;
            return;
        }
        int distance[MAX_NODES];
        int parent[MAX_NODES];
        bool done[MAX_NODES];

        for (int i = 0; i < nodes; i++) {
            distance[i] = INF;
            parent[i] = -1;
            done[i] = false;
        }
        distance[source] = 0;

        for (int step = 0; step < nodes; step++) {
            int best = -1;
            for (int node = 0; node < nodes; node++)
                if (!done[node] && (best == -1 || distance[node] < distance[best])) best = node;
            if (best == -1 || distance[best] == INF) break;
            done[best] = true;

            for (int next = 0; next < nodes; next++) {
                if (!matrix[best][next] || done[next]) continue;
                int candidate = distance[best] + matrix[best][next];
                if (candidate < distance[next]) {
                    distance[next] = candidate;
                    parent[next] = best;
                }
            }
        }

        cout << "shortest distances from " << source << ":" << endl;
        for (int node = 0; node < nodes; node++) {
            cout << "  to " << node << " : ";
            if (distance[node] == INF) { cout << "not found (no path from the source)" << endl; continue; }
            cout << distance[node] << "   path: ";
            printPath(parent, node);
            cout << endl;
        }
    }

    void printPath(int parent[], int node) const {
        if (parent[node] == -1) { cout << node; return; }
        printPath(parent, parent[node]);
        cout << " -> " << node;
    }
};

int main() {
    WeightedGraph graph(6);
    graph.addEdge(0, 1, 4);
    graph.addEdge(0, 2, 2);
    graph.addEdge(1, 2, 1);
    graph.addEdge(1, 3, 5);
    graph.addEdge(2, 3, 8);
    graph.addEdge(2, 4, 10);
    graph.addEdge(3, 4, 2);
    graph.addEdge(3, 5, 6);
    graph.addEdge(4, 5, 3);
    graph.display();
    graph.dijkstra(0);
    system("pause");
    return 0;
}
