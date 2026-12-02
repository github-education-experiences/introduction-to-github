// KEYWORDS: connected components undirected graph hostel block separate
// Disconnected hostel blocks
// Scenario: Disconnected hostel blocks. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int VERTICES = 7;

class Graph {
private:
    int matrix[VERTICES][VERTICES];
    string names[VERTICES];
    bool visited[VERTICES];

    void explore(int vertex) {
        visited[vertex] = true;
        cout << names[vertex] << " ";
        for (int next = 0; next < VERTICES; next++) {
            if (matrix[vertex][next] == 1 && !visited[next]) {
                explore(next);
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

    void countComponents() {
        for (int i = 0; i < VERTICES; i++) {
            visited[i] = false;
        }
        int components = 0;
        for (int i = 0; i < VERTICES; i++) {
            if (!visited[i]) {
                components++;
                cout << "Component " << components << ": ";
                explore(i);
                cout << endl;
            }
        }
        cout << "Total connected components: " << components << endl;
        if (components > 1) {
            cout << "The graph is not fully connected" << endl;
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
        graph.setName(0, "Gate");
    graph.setName(1, "Library");
    graph.setName(2, "Cafe");
    graph.setName(3, "Lab");
    graph.setName(4, "Hostel");
    graph.setName(5, "Ground");
    graph.setName(6, "Auditorium");
    graph.addEdge(0, 1);
    graph.addEdge(0, 2);
    graph.addEdge(1, 3);
    graph.addEdge(2, 3);
    graph.addEdge(4, 5);
    cout << (graph.isEmpty() ? "Graph is empty" : "Graph has edges") << endl;

    graph.countComponents();
    graph.addEdge(0, 99);

    system("pause");
    return 0;
}
