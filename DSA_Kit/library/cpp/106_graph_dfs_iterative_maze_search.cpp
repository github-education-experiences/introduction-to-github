// KEYWORDS: graph dfs iterative stack maze corridor discovery order
// Iterative DFS over a maze corridor graph
// Scenario: Iterative DFS over a maze corridor graph. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int VERTICES = 8;

class Graph {
private:
    int matrix[VERTICES][VERTICES];
    string names[VERTICES];

public:
    Graph() {
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                matrix[i][j] = 0;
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

    void addEdge(int from, int to) {
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        matrix[from][to] = 1;
        matrix[to][from] = 1;
    }

    void dfsIterative(int start) {
        // The recursion is replaced by an explicit stack of vertex numbers.
        if (start < 0 || start >= VERTICES) {
            cout << "Invalid start vertex" << endl;
            return;
        }
        bool visited[VERTICES];
        for (int i = 0; i < VERTICES; i++) {
            visited[i] = false;
        }
        int stack[VERTICES];
        int topIndex = -1;
        topIndex++;
        stack[topIndex] = start;

        cout << "Iterative DFS from " << names[start] << ": ";
        while (topIndex >= 0) {
            int current = stack[topIndex];
            topIndex--;
            if (visited[current]) {
                continue;
            }
            visited[current] = true;
            cout << names[current] << " ";
            for (int next = VERTICES - 1; next >= 0; next--) {
                if (matrix[current][next] == 1 && !visited[next]) {
                    topIndex++;
                    stack[topIndex] = next;
                }
            }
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
        graph.setName(0, "Alpha");
    graph.setName(1, "Bravo");
    graph.setName(2, "Charlie");
    graph.setName(3, "Delta");
    graph.setName(4, "Echo");
    graph.setName(5, "Foxtrot");
    graph.setName(6, "Golf");
    graph.setName(7, "Hotel");
    graph.addEdge(0, 1);
    graph.addEdge(0, 2);
    graph.addEdge(0, 3);
    graph.addEdge(1, 4);
    graph.addEdge(1, 5);
    graph.addEdge(2, 3);
    graph.addEdge(2, 5);
    graph.addEdge(3, 6);
    graph.addEdge(4, 7);
    graph.addEdge(5, 6);
    graph.addEdge(5, 7);
    graph.addEdge(6, 7);
    cout << (graph.isEmpty() ? "Graph is empty" : "Graph has edges") << endl;

    graph.display();
    graph.dfsIterative(0);
    graph.dfsIterative(99);

    system("pause");
    return 0;
}
