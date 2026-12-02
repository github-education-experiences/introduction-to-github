// KEYWORDS: cycle detection directed graph dfs depth first course prerequisite dag
// Circular course prerequisites
// Scenario: Circular course prerequisites. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int VERTICES = 6;

class Graph {
private:
    int matrix[VERTICES][VERTICES];
    string names[VERTICES];
    int state[VERTICES];
    bool found;
    int cycle[VERTICES + 1];
    int cycleLength;

    void visit(int vertex) {
        // WHITE = unvisited, GREY = on the current path, BLACK = finished.
        state[vertex] = 1;
        for (int next = 0; next < VERTICES && !found; next++) {
            if (matrix[vertex][next] != 1) {
                continue;
            }
            if (state[next] == 1) {
                found = true;
                cycle[0] = next;
                cycle[1] = vertex;
                cycleLength = 2;
                return;
            }
            if (state[next] == 0) {
                visit(next);
                if (found) {
                    if (cycleLength < VERTICES + 1) {
                        cycle[cycleLength] = vertex;
                        cycleLength++;
                    }
                    return;
                }
            }
        }
        state[vertex] = 2;
    }

public:
    Graph() {
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                matrix[i][j] = 0;
            }
            names[i] = "";
            state[i] = 0;
        }
        found = false;
        cycleLength = 0;
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Invalid vertex index" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int from, int to) {
        // Directed edge: from -> to only.
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        matrix[from][to] = 1;
    }

    void detectCycle() {
        for (int i = 0; i < VERTICES; i++) {
            state[i] = 0;
        }
        found = false;
        cycleLength = 0;
        for (int i = 0; i < VERTICES && !found; i++) {
            if (state[i] == 0) {
                visit(i);
            }
        }
        if (!found) {
            cout << "No cycle in the graph (it is a DAG)" << endl;
            return;
        }
        cout << "Cycle found: ";
        for (int i = 0; i < cycleLength; i++) {
            cout << names[cycle[i]];
            if (i + 1 < cycleLength) {
                cout << " -> ";
            }
        }
        cout << endl;
    }

    void display() {
        cout << "Directed adjacency matrix:" << endl;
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
        graph.setName(0, "A");
    graph.setName(1, "B");
    graph.setName(2, "C");
    graph.setName(3, "D");
    graph.setName(4, "E");
    graph.setName(5, "F");
    graph.addEdge(0, 1);
    graph.addEdge(1, 2);
    graph.addEdge(2, 3);
    graph.addEdge(3, 1);
    graph.addEdge(4, 5);
    cout << (graph.isEmpty() ? "Graph is empty" : "Graph has edges") << endl;

    graph.display();
    graph.detectCycle();
    graph.addEdge(0, 99);

    system("pause");
    return 0;
}
