// TEMPLATE: graph with adjacency matrix (BFS, DFS, components, cycle check)
// Keywords: graph, adjacency matrix, bfs, dfs, breadth first, depth first, vertices, edges
// No scenario: complete class plus main() running every traversal.
#include <iostream>
#include <queue>
using namespace std;

const int MAX_NODES = 20;

class MatrixGraph {
private:
    int matrix[MAX_NODES][MAX_NODES];
    int nodes;                       // nodes are numbered 0 .. nodes-1
    bool directed;

    void dfsVisit(int node, bool visited[]) const {
        visited[node] = true;
        cout << node << " ";
        for (int next = 0; next < nodes; next++)
            if (matrix[node][next] && !visited[next]) dfsVisit(next, visited);
    }

    bool hasCycleFrom(int node, bool visited[], int parent) const {
        visited[node] = true;
        for (int next = 0; next < nodes; next++) {
            if (!matrix[node][next]) continue;
            if (!visited[next]) { if (hasCycleFrom(next, visited, node)) return true; }
            else if (next != parent) return true;      // undirected only
        }
        return false;
    }

public:
    MatrixGraph(int total, bool isDirected = false) {
        nodes = total;
        directed = isDirected;
        for (int i = 0; i < MAX_NODES; i++)
            for (int j = 0; j < MAX_NODES; j++) matrix[i][j] = 0;
    }

    void addEdge(int from, int to, int weight = 1) {
        if (from < 0 || to < 0 || from >= nodes || to >= nodes) return;
        matrix[from][to] = weight;
        if (!directed) matrix[to][from] = weight;
    }

    int degree(int node) const {
        if (node < 0 || node >= nodes) { return -1; }
        int total = 0;
        for (int i = 0; i < nodes; i++) if (matrix[node][i]) total++;
        return total;
    }

    void display() const {
        cout << "    ";
        for (int j = 0; j < nodes; j++) cout << j << " ";
        cout << endl;
        for (int i = 0; i < nodes; i++) {
            cout << i << " : ";
            for (int j = 0; j < nodes; j++) cout << matrix[i][j] << " ";
            cout << endl;
        }
    }

    void bfs(int start) const {
        bool visited[MAX_NODES] = {false};
        queue<int> line;
        visited[start] = true;
        line.push(start);
        cout << "BFS from " << start << " : ";
        while (!line.empty()) {
            int node = line.front(); line.pop();
            cout << node << " ";
            for (int next = 0; next < nodes; next++)
                if (matrix[node][next] && !visited[next]) { visited[next] = true; line.push(next); }
        }
        cout << endl;
    }

    void dfs(int start) const {
        bool visited[MAX_NODES] = {false};
        cout << "DFS from " << start << " : ";
        dfsVisit(start, visited);
        cout << endl;
    }

    int components() const {
        bool visited[MAX_NODES] = {false};
        int total = 0;
        for (int node = 0; node < nodes; node++) {
            if (visited[node]) continue;
            total++;
            cout << "component " << total << " : ";
            dfsVisit(node, visited);
            cout << endl;
        }
        return total;
    }

    bool hasCycle() const {
        if (directed) {
            // colour marking for a directed graph
            int colour[MAX_NODES] = {0};
            for (int node = 0; node < nodes; node++)
                if (colour[node] == 0) {
                    if (directedCycle(node, colour)) return true;
                }
            return false;
        }
        bool visited[MAX_NODES] = {false};
        for (int node = 0; node < nodes; node++)
            if (!visited[node] && hasCycleFrom(node, visited, -1)) return true;
        return false;
    }

    bool directedCycle(int node, int colour[]) const {
        colour[node] = 1;                        // 1 = on the stack
        for (int next = 0; next < nodes; next++) {
            if (!matrix[node][next]) continue;
            if (colour[next] == 1) return true;
            if (colour[next] == 0 && directedCycle(next, colour)) return true;
        }
        colour[node] = 2;                        // 2 = finished
        return false;
    }
};

int main() {
    MatrixGraph graph(6, false);                 // 6 nodes, undirected
    graph.addEdge(0, 1);
    graph.addEdge(0, 2);
    graph.addEdge(1, 3);
    graph.addEdge(2, 3);
    graph.addEdge(4, 5);                         // a separate component
    graph.display();

    if (graph.degree(9) == -1) cout << "node 9 not found in this graph" << endl;
    graph.bfs(0);
    graph.dfs(0);
    cout << "degree of 1   : " << graph.degree(1) << endl;
    cout << "components    : " << graph.components() << endl;
    cout << "has cycle     : " << (graph.hasCycle() ? "yes" : "no") << endl;

    MatrixGraph tree(4, false);
    tree.addEdge(0, 1); tree.addEdge(1, 2); tree.addEdge(2, 3);
    cout << "tree cycle    : " << (tree.hasCycle() ? "yes" : "no") << endl;

    MatrixGraph dag(4, true);
    dag.addEdge(0, 1); dag.addEdge(1, 2); dag.addEdge(2, 3);
    cout << "dag cycle     : " << (dag.hasCycle() ? "yes" : "no") << endl;
    cout << "dag bfs 0     : "; dag.bfs(0);
    system("pause");
    return 0;
}
