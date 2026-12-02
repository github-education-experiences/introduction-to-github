// KEYWORDS: bfs shortest path parent hops path graph sectors route
// Fewest hops between sectors
// Scenario: Fewest hops between sectors. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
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

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Vertex not found: index out of range" << endl;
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

    void shortestPath(int start, int goal) {
        // BFS stores the parent of every vertex, so the path can be rebuilt.
        if (start < 0 || goal < 0 || start >= VERTICES || goal >= VERTICES) {
            cout << "Vertex not found: start or goal out of range" << endl;
            return;
        }
        bool visited[VERTICES];
        int parent[VERTICES];
        int distance[VERTICES];
        for (int i = 0; i < VERTICES; i++) {
            visited[i] = false;
            parent[i] = -1;
            distance[i] = -1;
        }
        int queue[VERTICES];
        int front = 0;
        int rear = 0;
        visited[start] = true;
        distance[start] = 0;
        queue[rear] = start;
        rear++;

        while (front < rear) {
            int current = queue[front];
            front++;
            for (int next = 0; next < VERTICES; next++) {
                if (matrix[current][next] == 1 && !visited[next]) {
                    visited[next] = true;
                    parent[next] = current;
                    distance[next] = distance[current] + 1;
                    queue[rear] = next;
                    rear++;
                }
            }
        }
        if (!visited[goal]) {
            cout << "No path found from " << names[start] << " to " << names[goal] << endl;
            return;
        }
        showPath(goal, parent, distance[goal]);
    }

    void showPath(int goal, int parent[], int hops) {
        cout << "Shortest path (" << hops << " hops): ";
        int chain[VERTICES];
        int length = 0;
        int walk = goal;
        while (walk != -1 && length < VERTICES) {
            chain[length] = walk;
            length++;
            walk = parent[walk];
        }
        for (int i = length - 1; i >= 0; i--) {
            cout << names[chain[i]];
            if (i > 0) {
                cout << " -> ";
            }
        }
        cout << endl;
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
    graph.shortestPath(0, 6);
    graph.shortestPath(0, 99);

    system("pause");
    return 0;
}
