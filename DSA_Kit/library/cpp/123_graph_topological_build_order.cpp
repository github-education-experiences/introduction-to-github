// KEYWORDS: topological sort dag build order dependency indegree
// Project build order by topological sort
// Scenario: Project build order by topological sort. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int VERTICES = 6;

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
        // from must be finished before to starts.
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        matrix[from][to] = 1;
    }

    void buildIndegree(int indegree[]) {
        for (int i = 0; i < VERTICES; i++) {
            indegree[i] = 0;
        }
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                if (matrix[i][j] == 1) {
                    indegree[j]++;
                }
            }
        }
    }

    void topologicalSort() {
        // Kahn's method: start with every vertex that has no prerequisite.
        int indegree[VERTICES];
        buildIndegree(indegree);
        int queue[VERTICES];
        int front = 0;
        int rear = 0;
        for (int i = 0; i < VERTICES; i++) {
            if (indegree[i] == 0) {
                queue[rear] = i;
                rear++;
            }
        }
        int order[VERTICES];
        int served = 0;
        while (front < rear) {
            int current = queue[front];
            front++;
            order[served] = current;
            served++;
            for (int next = 0; next < VERTICES; next++) {
                if (matrix[current][next] == 1) {
                    indegree[next]--;
                    if (indegree[next] == 0) {
                        queue[rear] = next;
                        rear++;
                    }
                }
            }
        }
        if (served < VERTICES) {
            cout << "Cycle detected: no valid topological order exists" << endl;
            return;
        }
        printOrder(order, served);
    }

    void printOrder(int order[], int served) {
        cout << "Topological order: ";
        for (int i = 0; i < served; i++) {
            cout << names[order[i]];
            if (i + 1 < served) {
                cout << " -> ";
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
        graph.setName(0, "Design");
    graph.setName(1, "Database");
    graph.setName(2, "Backend");
    graph.setName(3, "Frontend");
    graph.setName(4, "Testing");
    graph.setName(5, "Deploy");
    graph.addEdge(0, 1);
    graph.addEdge(0, 3);
    graph.addEdge(1, 2);
    graph.addEdge(3, 2);
    graph.addEdge(2, 4);
    graph.addEdge(4, 5);
    cout << (graph.isEmpty() ? "Graph is empty" : "Graph has edges") << endl;

    graph.topologicalSort();
    graph.addEdge(0, 99);

    system("pause");
    return 0;
}
