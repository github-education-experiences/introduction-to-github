// KEYWORDS: dijkstra shortest path weighted graph city road cost distance
// Cheapest road route between cities
// Scenario: Cheapest road route between cities. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int VERTICES = 8;
const int INF = 1000000;

class Graph {
private:
    int cost[VERTICES][VERTICES];
    string names[VERTICES];

public:
    Graph() {
        // cost[i][j] is the weight of the edge i-j, INF when there is no road.
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                cost[i][j] = (i == j) ? 0 : INF;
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

    void addEdge(int from, int to, int weight) {
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        if (weight < 0) {
            cout << "Negative weight not allowed for Dijkstra" << endl;
            return;
        }
        cost[from][to] = weight;
        cost[to][from] = weight;
    }

    void dijkstra(int source) {
        if (source < 0 || source >= VERTICES) {
            cout << "Invalid source vertex" << endl;
            return;
        }
        int distance[VERTICES];
        int previous[VERTICES];
        bool done[VERTICES];

        for (int i = 0; i < VERTICES; i++) {
            distance[i] = INF;
            previous[i] = -1;
            done[i] = false;
        }
        distance[source] = 0;

        for (int round = 0; round < VERTICES; round++) {
            // Pick the closest vertex that is not finished yet.
            int best = -1;
            for (int i = 0; i < VERTICES; i++) {
                if (!done[i] && distance[i] < INF) {
                    if (best == -1 || distance[i] < distance[best]) {
                        best = i;
                    }
                }
            }
            if (best == -1) {
                break;
            }
            done[best] = true;
            for (int next = 0; next < VERTICES; next++) {
                if (cost[best][next] < INF && cost[best][next] > 0) {
                    int candidate = distance[best] + cost[best][next];
                    if (candidate < distance[next]) {
                        distance[next] = candidate;
                        previous[next] = best;
                    }
                }
            }
        }

        report(source, distance, previous);
    }

    void report(int source, int distance[], int previous[]) {
        cout << "Shortest distances from " << names[source] << ":" << endl;
        for (int i = 0; i < VERTICES; i++) {
            cout << "  " << names[i] << " : ";
            if (distance[i] == INF) {
                cout << "not reachable" << endl;
            } else {
                cout << distance[i] << "   path: ";
                printPath(previous, i);
                cout << endl;
            }
        }
    }

    void printPath(int previous[], int target) {
        if (previous[target] == -1) {
            cout << names[target];
            return;
        }
        int chain[VERTICES];
        int length = 0;
        int walk = target;
        while (walk != -1 && length < VERTICES) {
            chain[length] = walk;
            length++;
            walk = previous[walk];
        }
        for (int i = length - 1; i >= 0; i--) {
            cout << names[chain[i]];
            if (i > 0) {
                cout << " -> ";
            }
        }
    }

    void display() {
        cout << "Weighted matrix (INF = no road):" << endl;
        for (int i = 0; i < VERTICES; i++) {
            cout << names[i] << " ";
            for (int j = 0; j < VERTICES; j++) {
                if (cost[i][j] == INF) {
                    cout << "INF ";
                } else {
                    cout << cost[i][j] << " ";
                }
            }
            cout << endl;
        }
    }
    bool isEmpty() {
        // A graph with no edges at all is reported as empty.
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                if (cost[i][j] != 0 && cost[i][j] != INF) {
                    return false;
                }
            }
        }
        return true;
    }
};

int main() {
    Graph graph;
        graph.setName(0, "Lahore");
    graph.setName(1, "Sialkot");
    graph.setName(2, "Islamabad");
    graph.setName(3, "Faisalabad");
    graph.setName(4, "Multan");
    graph.setName(5, "Karachi");
    graph.setName(6, "Quetta");
    graph.setName(7, "Peshawar");
    graph.addEdge(0, 1, 12);
    graph.addEdge(0, 2, 27);
    graph.addEdge(0, 3, 14);
    graph.addEdge(0, 4, 31);
    graph.addEdge(1, 2, 19);
    graph.addEdge(2, 7, 16);
    graph.addEdge(2, 3, 22);
    graph.addEdge(3, 4, 14);
    graph.addEdge(4, 6, 35);
    graph.addEdge(4, 5, 38);
    graph.addEdge(6, 5, 30);
    graph.addEdge(2, 4, 26);
    graph.addEdge(1, 3, 25);
    cout << (graph.isEmpty() ? "Graph is empty" : "Graph has edges") << endl;

    graph.display();
    graph.dijkstra(0);
    graph.dijkstra(99);
    graph.addEdge(0, 1, -5);

    system("pause");
    return 0;
}
