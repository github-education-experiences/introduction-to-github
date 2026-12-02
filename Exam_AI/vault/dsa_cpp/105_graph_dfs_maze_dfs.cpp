// KEYWORDS: graph dfs depth first maze path discovery order
// Maze search depth first
// Scenario: Maze search depth first. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int VERTICES = 8;

class Graph {
private:
    int matrix[VERTICES][VERTICES];
    string names[VERTICES];
    bool visited[VERTICES];
    int order[VERTICES];
    int seen;

    void dfsVisit(int vertex) {
        // Depth first: mark, record, then dive into the first unvisited neighbour.
        visited[vertex] = true;
        order[seen] = vertex;
        seen++;
        cout << names[vertex] << " ";
        for (int next = 0; next < VERTICES; next++) {
            if (matrix[vertex][next] == 1 && !visited[next]) {
                dfsVisit(next);
            }
        }
    }

public:
    Graph() {
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                matrix[i][j] = 0;
            }
            names[i] = "";
            visited[i] = false;
        }
        seen = 0;
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Invalid vertex index" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int from, int to) {
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        matrix[from][to] = 1;
        matrix[to][from] = 1;
    }

    void dfs(int start) {
        if (start < 0 || start >= VERTICES) {
            cout << "Invalid start vertex" << endl;
            return;
        }
        for (int i = 0; i < VERTICES; i++) {
            visited[i] = false;
        }
        seen = 0;
        cout << "DFS from " << names[start] << ": ";
        dfsVisit(start);
        cout << endl;
        cout << "Discovery order: ";
        for (int i = 0; i < seen; i++) {
            cout << names[order[i]] << " ";
        }
        cout << endl;
        for (int i = 0; i < VERTICES; i++) {
            if (!visited[i]) {
                cout << "Not reachable from " << names[start] << ": " << names[i] << endl;
            }
        }
    }

    void display() {
        cout << "Adjacency matrix:" << endl;
        for (int i = 0; i < VERTICES; i++) {
            cout << names[i] << " ";
            for (int j = 0; j < VERTICES; j++) {
                cout << matrix[i][j] << " ";
            }
            cout << endl;
        }
    }
    bool isEmpty() {
        // A graph with no edges at all is reported as empty.
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                if (matrix[i][j] != 0) {
                    return false;
                }
            }
        }
        return true;
    }
};

int main() {
    Graph graph;
    
    cout << (graph.isEmpty() ? "Graph is empty" : "Graph has edges") << endl;

    graph.display();
    graph.dfs(0);
    graph.dfs(1);
    graph.dfs(99);

    system("pause");
    return 0;
}
