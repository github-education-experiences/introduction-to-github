// KEYWORDS: graph adjacency matrix bfs airspace sector reachable level
// Airspace sector network breadth first
// Scenario: Airspace sector network breadth first. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int VERTICES = 8;

class Graph {
private:
    int matrix[VERTICES][VERTICES];
    string names[VERTICES];
    int edgeCount;

public:
    Graph() {
        // Row i, column j holds 1 when there is an edge from i to j.
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                matrix[i][j] = 0;
            }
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

    void addEdge(int from, int to) {
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        matrix[from][to] = 1;
        matrix[to][from] = 1;
        edgeCount++;
    }

    void display() {
        cout << "Adjacency matrix (" << VERTICES << " x " << VERTICES << "):" << endl;
        cout << "     ";
        for (int i = 0; i < VERTICES; i++) {
            cout << names[i] << " ";
        }
        cout << endl;
        for (int i = 0; i < VERTICES; i++) {
            cout << names[i] << "    ";
            for (int j = 0; j < VERTICES; j++) {
                cout << matrix[i][j] << " ";
            }
            cout << endl;
        }
        cout << "Edges: " << edgeCount << endl;
    }

    void bfs(int start) {
        // BFS uses a plain array as a queue: enqueue at rear, serve from front.
        if (start < 0 || start >= VERTICES) {
            cout << "Invalid start vertex" << endl;
            return;
        }
        bool visited[VERTICES];
        for (int i = 0; i < VERTICES; i++) {
            visited[i] = false;
        }
        int queue[VERTICES];
        int front = 0;
        int rear = 0;
        int level[VERTICES];

        visited[start] = true;
        level[start] = 0;
        queue[rear] = start;
        rear++;

        cout << "BFS from " << names[start] << ": ";
        while (front < rear) {
            int current = queue[front];
            front++;
            cout << names[current] << "(level " << level[current] << ") ";
            for (int next = 0; next < VERTICES; next++) {
                if (matrix[current][next] == 1 && !visited[next]) {
                    visited[next] = true;
                    level[next] = level[current] + 1;
                    queue[rear] = next;
                    rear++;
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

    void neighbors(int vertex) {
        if (vertex < 0 || vertex >= VERTICES) {
            cout << "Invalid vertex" << endl;
            return;
        }
        cout << "Neighbours of " << names[vertex] << ": ";
        for (int i = 0; i < VERTICES; i++) {
            if (matrix[vertex][i] == 1) {
                cout << names[i] << " ";
            }
        }
        cout << endl;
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
    graph.bfs(0);
    graph.neighbors(0);

    graph.addEdge(0, 99);
    graph.bfs(99);

    system("pause");
    return 0;
}
