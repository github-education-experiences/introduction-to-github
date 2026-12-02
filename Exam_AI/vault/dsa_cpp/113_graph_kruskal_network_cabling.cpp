// KEYWORDS: kruskal minimum spanning tree network cable building cost cycle
// Network cabling with Kruskal
// Scenario: Network cabling with Kruskal. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int VERTICES = 8;
const int MAX_EDGES = 13;

class Graph {
private:
    string names[VERTICES];
    int from[MAX_EDGES];
    int to[MAX_EDGES];
    int weight[MAX_EDGES];
    int edgeCount;

    int findRoot(int parent[], int vertex) {
        // Follow the parent chain until a vertex is its own parent.
        while (parent[vertex] != vertex) {
            vertex = parent[vertex];
        }
        return vertex;
    }

public:
    Graph() {
        // Kruskal keeps a flat list of edges sorted by weight.
        for (int i = 0; i < VERTICES; i++) {
            names[i] = "";
        }
        edgeCount = 0;
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Invalid vertex index" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int one, int two, int cost) {
        if (one < 0 || two < 0 || one >= VERTICES || two >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        if (edgeCount >= MAX_EDGES) {
            cout << "Edge list overflow: no room for more edges" << endl;
            return;
        }
        from[edgeCount] = one;
        to[edgeCount] = two;
        weight[edgeCount] = cost;
        edgeCount++;
    }

    void sortEdges() {
        // Simple selection sort on the small edge list.
        for (int i = 0; i < edgeCount - 1; i++) {
            int smallest = i;
            for (int j = i + 1; j < edgeCount; j++) {
                if (weight[j] < weight[smallest]) {
                    smallest = j;
                }
            }
            if (smallest != i) {
                int hold = weight[i];
                weight[i] = weight[smallest];
                weight[smallest] = hold;
                hold = from[i];
                from[i] = from[smallest];
                from[smallest] = hold;
                hold = to[i];
                to[i] = to[smallest];
                to[smallest] = hold;
            }
        }
    }

    void kruskal() {
        if (edgeCount == 0) {
            cout << "No edges in the graph" << endl;
            return;
        }
        sortEdges();
        int parent[VERTICES];
        for (int i = 0; i < VERTICES; i++) {
            parent[i] = i;
        }
        int total = 0;
        int chosen = 0;
        cout << "Kruskal minimum spanning tree:" << endl;
        for (int i = 0; i < edgeCount; i++) {
            int rootOne = findRoot(parent, from[i]);
            int rootTwo = findRoot(parent, to[i]);
            if (rootOne == rootTwo) {
                cout << "  skipped " << names[from[i]] << " - " << names[to[i]]
                     << " : it would close a cycle" << endl;
                continue;
            }
            parent[rootOne] = rootTwo;
            cout << "  " << names[from[i]] << " - " << names[to[i]]
                 << " : " << weight[i] << endl;
            total = total + weight[i];
            chosen++;
        }
        cout << "Edges in the tree: " << chosen << "  Total cost: " << total << endl;
        if (chosen < VERTICES - 1) {
            cout << "Graph is disconnected: the tree does not cover every vertex" << endl;
        }
    }
    bool isEmpty() {
        // A graph with no edges at all is reported as empty.
        return edgeCount == 0;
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

    graph.kruskal();
    graph.addEdge(0, 99, 3);

    system("pause");
    return 0;
}
