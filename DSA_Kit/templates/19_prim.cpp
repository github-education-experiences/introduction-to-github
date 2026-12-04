// TEMPLATE: Prim minimum spanning tree (weighted undirected graph)
// Keywords: prim, mst, minimum spanning tree, spanning, total weight
// No scenario: complete class plus main() printing each chosen edge and the total.
#include <iostream>
using namespace std;

const int MAX_NODES = 20;
const int INF = 1000000;

class PrimGraph {
private:
    int matrix[MAX_NODES][MAX_NODES];
    int nodes;

public:
    PrimGraph(int total) {
        nodes = total;
        for (int i = 0; i < MAX_NODES; i++)
            for (int j = 0; j < MAX_NODES; j++) matrix[i][j] = 0;
    }

    void addEdge(int from, int to, int weight) {
        matrix[from][to] = weight;
        matrix[to][from] = weight;
    }

    int prim(int start) const {
        if (nodes == 0) { cout << "graph is empty, no tree to build" << endl; return 0; }
        if (start < 0 || start >= nodes) {
            cout << "start node " << start << " not found in this graph" << endl;
            return 0;
        }
        int best[MAX_NODES];        // cheapest edge that reaches each node
        int parent[MAX_NODES];
        bool inTree[MAX_NODES];
        for (int i = 0; i < nodes; i++) { best[i] = INF; parent[i] = -1; inTree[i] = false; }
        best[start] = 0;

        int total = 0;
        cout << "edges chosen by Prim from " << start << ":" << endl;
        for (int step = 0; step < nodes; step++) {
            int node = -1;
            for (int i = 0; i < nodes; i++)
                if (!inTree[i] && (node == -1 || best[i] < best[node])) node = i;
            if (node == -1 || best[node] == INF) { cout << "  graph is disconnected" << endl; break; }

            inTree[node] = true;
            if (parent[node] != -1) {
                cout << "  " << parent[node] << " - " << node << "  weight " << best[node] << endl;
                total += best[node];
            }

            for (int next = 0; next < nodes; next++) {
                if (!matrix[node][next] || inTree[next]) continue;
                if (matrix[node][next] < best[next]) {
                    best[next] = matrix[node][next];
                    parent[next] = node;
                }
            }
        }
        cout << "total weight: " << total << endl;
        return total;
    }
};

int main() {
    PrimGraph graph(6);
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
    graph.prim(0);
    system("pause");
    return 0;
}
