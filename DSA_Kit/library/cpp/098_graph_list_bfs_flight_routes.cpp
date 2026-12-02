// KEYWORDS: graph adjacency list bfs flight route network level reachable
// Flight route network adjacency list
// Scenario: Flight route network adjacency list. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int VERTICES = 8;

class EdgeNode {
public:
    int to;
    EdgeNode* next;

    EdgeNode(int vertex) {
        to = vertex;
        next = NULL;
    }
};

class Graph {
private:
    string names[VERTICES];
    EdgeNode* heads[VERTICES];
    int edgeCount;

public:
    Graph() {
        // heads[i] is the start of the neighbour list of vertex i.
        for (int i = 0; i < VERTICES; i++) {
            heads[i] = NULL;
            names[i] = "";
        }
        edgeCount = 0;
    }

    ~Graph() {
        for (int i = 0; i < VERTICES; i++) {
            EdgeNode* walk = heads[i];
            while (walk != NULL) {
                EdgeNode* old = walk;
                walk = walk->next;
                delete old;
            }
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
        EdgeNode* fresh = new EdgeNode(to);
        fresh->next = heads[from];
        heads[from] = fresh;
        EdgeNode* mirror = new EdgeNode(from);
        mirror->next = heads[to];
        heads[to] = mirror;
        edgeCount++;
    }

    void display() {
        cout << "Adjacency list:" << endl;
        for (int i = 0; i < VERTICES; i++) {
            cout << names[i] << " -> ";
            EdgeNode* walk = heads[i];
            while (walk != NULL) {
                cout << names[walk->to] << " ";
                walk = walk->next;
            }
            cout << endl;
        }
        cout << "Edges: " << edgeCount << endl;
    }

    void bfs(int start) {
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
            EdgeNode* walk = heads[current];
            while (walk != NULL) {
                if (!visited[walk->to]) {
                    visited[walk->to] = true;
                    level[walk->to] = level[current] + 1;
                    queue[rear] = walk->to;
                    rear++;
                }
                walk = walk->next;
            }
        }
        cout << endl;

        for (int i = 0; i < VERTICES; i++) {
            if (!visited[i]) {
                cout << "Not reachable from " << names[start] << ": " << names[i] << endl;
            }
        }
    }
    bool isEmpty() {
        // A graph with no edges at all is reported as empty.
        for (int i = 0; i < VERTICES; i++) {
            if (heads[i] != NULL) {
                return false;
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

    graph.addEdge(0, 99);

    system("pause");
    return 0;
}
