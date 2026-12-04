// TEMPLATE: topological sort (directed acyclic graph, Kahn + DFS)
// Keywords: topological sort, topo, kahn, indegree, dependency order, build order
// No scenario: complete class plus main() showing both methods and a cycle report.
#include <iostream>
#include <queue>
using namespace std;

const int MAX_NODES = 20;

class DagGraph {
private:
    int matrix[MAX_NODES][MAX_NODES];
    int nodes;

    bool dfsVisit(int node, bool visited[], bool onStack[], int order[], int& position) const {
        visited[node] = true;
        onStack[node] = true;
        for (int next = 0; next < nodes; next++) {
            if (!matrix[node][next]) continue;
            if (onStack[next]) return false;                  // back edge -> cycle
            if (!visited[next] && !dfsVisit(next, visited, onStack, order, position)) return false;
        }
        onStack[node] = false;
        order[position--] = node;                             // finished last -> later
        return true;
    }

public:
    DagGraph(int total) {
        nodes = total;
        for (int i = 0; i < MAX_NODES; i++)
            for (int j = 0; j < MAX_NODES; j++) matrix[i][j] = 0;
    }

    void addEdge(int from, int to) {
        if (from < 0 || to < 0 || from >= nodes || to >= nodes) {
            cout << "edge " << from << " -> " << to << " : node not found" << endl;
            return;
        }
        matrix[from][to] = 1;               // from must come before to
    }   // from must come first

    bool kahn() const {
        if (nodes == 0) { cout << "graph is empty, nothing to sort" << endl; return false; }
        int indegree[MAX_NODES] = {0};
        for (int from = 0; from < nodes; from++)
            for (int to = 0; to < nodes; to++)
                if (matrix[from][to]) indegree[to]++;

        queue<int> ready;
        for (int node = 0; node < nodes; node++) if (indegree[node] == 0) ready.push(node);

        int seen = 0;
        cout << "Kahn order    : ";
        while (!ready.empty()) {
            int node = ready.front(); ready.pop();
            cout << node << " ";
            seen++;
            for (int next = 0; next < nodes; next++)
                if (matrix[node][next] && --indegree[next] == 0) ready.push(next);
        }
        cout << endl;
        if (seen != nodes) { cout << "cycle found: no topological order" << endl; return false; }
        return true;
    }

    bool dfsSort() const {
        bool visited[MAX_NODES] = {false};
        bool onStack[MAX_NODES] = {false};
        int order[MAX_NODES];
        int position = nodes - 1;
        for (int node = 0; node < nodes; node++)
            if (!visited[node] && !dfsVisit(node, visited, onStack, order, position)) {
                cout << "DFS order     : cycle found" << endl;
                return false;
            }
        cout << "DFS order     : ";
        for (int i = 0; i < nodes; i++) cout << order[i] << " ";
        cout << endl;
        return true;
    }
};

int main() {
    DagGraph graph(6);
    graph.addEdge(5, 2);        // 5 before 2
    graph.addEdge(5, 0);
    graph.addEdge(4, 0);
    graph.addEdge(4, 1);
    graph.addEdge(2, 3);
    graph.addEdge(3, 1);
    graph.kahn();
    graph.dfsSort();

    DagGraph cyclic(3);
    cyclic.addEdge(0, 1);
    cyclic.addEdge(1, 2);
    cyclic.addEdge(2, 0);
    cyclic.kahn();
    cyclic.dfsSort();
    system("pause");
    return 0;
}
