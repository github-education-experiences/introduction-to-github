// KEYWORDS: prim minimum spanning tree weighted graph tower coverage total cost
// Minimum road cost to connect all sectors
// Scenario: Minimum road cost to connect all sectors. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int VERTICES = 8;
const int INF = 1000000;

class Graph {
private:
    int cost[VERTICES][VERTICES];
    string names[VERTICES];

public:
    Graph() {
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                cost[i][j] = (i == j) ? 0 : INF;
            }
            names[i] = "";
        }
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Invalid vertex index" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int from, int to, int weight) {
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        if (weight < 0) {
            cout << "Negative weight not allowed" << endl;
            return;
        }
        cost[from][to] = weight;
        cost[to][from] = weight;
    }

    int cheapest(int key[], bool inTree[]) {
        int best = -1;
        for (int i = 0; i < VERTICES; i++) {
            if (!inTree[i] && key[i] < INF) {
                if (best == -1 || key[i] < key[best]) {
                    best = i;
                }
            }
        }
        return best;
    }

    void prim(int start) {
        if (start < 0 || start >= VERTICES) {
            cout << "Invalid start vertex" << endl;
            return;
        }
        int key[VERTICES];
        int parent[VERTICES];
        bool inTree[VERTICES];

        for (int i = 0; i < VERTICES; i++) {
            key[i] = INF;
            parent[i] = -1;
            inTree[i] = false;
        }
        key[start] = 0;

        int total = 0;
        cout << "Minimum spanning tree from " << names[start] << ":" << endl;
        for (int round = 0; round < VERTICES; round++) {
            int best = cheapest(key, inTree);
            if (best == -1) {
                cout << "Graph is disconnected: some vertices are unreachable" << endl;
                break;
            }
            inTree[best] = true;
            if (parent[best] != -1) {
                cout << "  " << names[parent[best]] << " - " << names[best]
                     << " : " << key[best] << endl;
                total = total + key[best];
            }
            for (int next = 0; next < VERTICES; next++) {
                if (cost[best][next] < INF && cost[best][next] > 0 && !inTree[next]) {
                    if (cost[best][next] < key[next]) {
                        key[next] = cost[best][next];
                        parent[next] = best;
                    }
                }
            }
        }
        cout << "Total cost of the tree: " << total << endl;
    }
    bool isEmpty() {
        // A graph with no edges at all is reported as empty.
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                if (cost[i][j] != 0 && cost[i][j] != INF) {
                    return false;
                }
            }
        }
        return true;
    }
};

int main() {
    Graph graph;
        graph.setName(0, "Lahore");
    graph.setName(1, "Sialkot");
    graph.setName(2, "Islamabad");
    graph.setName(3, "Faisalabad");
    graph.setName(4, "Multan");
    graph.setName(5, "Karachi");
    graph.setName(6, "Quetta");
    graph.setName(7, "Peshawar");
    graph.addEdge(0, 1, 12);
    graph.addEdge(0, 2, 27);
    graph.addEdge(0, 3, 14);
    graph.addEdge(0, 4, 31);
    graph.addEdge(1, 2, 19);
    graph.addEdge(2, 7, 16);
    graph.addEdge(2, 3, 22);
    graph.addEdge(3, 4, 14);
    graph.addEdge(4, 6, 35);
    graph.addEdge(4, 5, 38);
    graph.addEdge(6, 5, 30);
    graph.addEdge(2, 4, 26);
    graph.addEdge(1, 3, 25);
    cout << (graph.isEmpty() ? "Graph is empty" : "Graph has edges") << endl;

    graph.prim(0);
    graph.prim(99);

    system("pause");
    return 0;
}
