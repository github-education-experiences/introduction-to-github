// TEMPLATE: graph with adjacency list (BFS, DFS, components)
// Keywords: adjacency list, graph nodes edges, bfs, dfs, linked graph, sparse graph
// No scenario: complete class plus main() running every traversal.
#include <iostream>
#include <queue>
using namespace std;

struct EdgeNode {
    int to;
    int weight;
    EdgeNode* next;
    EdgeNode(int target, int w) : to(target), weight(w), next(NULL) {}
};

class ListGraph {
private:
    EdgeNode** heads;            // heads[i] is the list of neighbours of node i
    int nodes;
    bool directed;

    void dfsVisit(int node, bool visited[]) const {
        visited[node] = true;
        cout << node << " ";
        for (EdgeNode* walk = heads[node]; walk != NULL; walk = walk->next)
            if (!visited[walk->to]) dfsVisit(walk->to, visited);
    }

public:
    ListGraph(int total, bool isDirected = false) {
        nodes = total;
        directed = isDirected;
        heads = new EdgeNode*[nodes];
        for (int i = 0; i < nodes; i++) heads[i] = NULL;
    }

    ~ListGraph() {
        for (int i = 0; i < nodes; i++) {
            EdgeNode* walk = heads[i];
            while (walk != NULL) { EdgeNode* next = walk->next; delete walk; walk = next; }
        }
        delete[] heads;
    }

    void addEdge(int from, int to, int weight = 1) {
        if (from < 0 || to < 0 || from >= nodes || to >= nodes) return;
        EdgeNode* node = new EdgeNode(to, weight);
        node->next = heads[from];
        heads[from] = node;
        if (!directed) {
            EdgeNode* back = new EdgeNode(from, weight);
            back->next = heads[to];
            heads[to] = back;
        }
    }

    int degree(int node) const {
        if (node < 0 || node >= nodes) return -1;
        int total = 0;
        for (EdgeNode* walk = heads[node]; walk != NULL; walk = walk->next) total++;
        return total;
    }

    void display() const {
        for (int node = 0; node < nodes; node++) {
            cout << node << " : ";
            for (EdgeNode* walk = heads[node]; walk != NULL; walk = walk->next)
                cout << walk->to << "(w" << walk->weight << ") -> ";
            cout << "NULL" << endl;
        }
    }

    void bfs(int start) const {
        bool* visited = new bool[nodes];
        for (int i = 0; i < nodes; i++) visited[i] = false;
        queue<int> line;
        visited[start] = true;
        line.push(start);
        cout << "BFS from " << start << " : ";
        while (!line.empty()) {
            int node = line.front(); line.pop();
            cout << node << " ";
            for (EdgeNode* walk = heads[node]; walk != NULL; walk = walk->next)
                if (!visited[walk->to]) { visited[walk->to] = true; line.push(walk->to); }
        }
        cout << endl;
        delete[] visited;
    }

    void dfs(int start) const {
        bool* visited = new bool[nodes];
        for (int i = 0; i < nodes; i++) visited[i] = false;
        cout << "DFS from " << start << " : ";
        dfsVisit(start, visited);
        cout << endl;
        delete[] visited;
    }

    int components() const {
        bool* visited = new bool[nodes];
        for (int i = 0; i < nodes; i++) visited[i] = false;
        int total = 0;
        for (int node = 0; node < nodes; node++) {
            if (visited[node]) continue;
            total++;
            cout << "component " << total << " : ";
            dfsVisit(node, visited);
            cout << endl;
        }
        delete[] visited;
        return total;
    }
};

int main() {
    ListGraph graph(6, false);
    graph.addEdge(0, 1);
    graph.addEdge(0, 2);
    graph.addEdge(1, 3);
    graph.addEdge(2, 3);
    graph.addEdge(4, 5);
    graph.display();

    if (graph.degree(9) == -1) cout << "node 9 not found in this graph" << endl;
    graph.bfs(0);
    graph.dfs(0);
    cout << "degree of 0   : " << graph.degree(0) << endl;
    cout << "components    : " << graph.components() << endl;

    ListGraph weighted(4, true);
    weighted.addEdge(0, 1, 5);
    weighted.addEdge(0, 2, 3);
    weighted.addEdge(2, 3, 7);
    weighted.display();
    weighted.bfs(0);
    system("pause");
    return 0;
}
