// KEYWORDS: bellman ford shortest path negative weight edge relaxation single source graph distance vector routing
#include <iostream>
#include <string>

const int MAX_VERTICES = 20;
const int INFINITY_VALUE = 1000000;

struct PathEdge {
    int from;
    int to;
    int weight;
};

class WeightedGraph {
private:
    PathEdge edges[100];
    int edgeCount;
    int vertexCount;
    std::string names[MAX_VERTICES];

    void printPath(int previous[], int target) const {
        int route[MAX_VERTICES];
        int length = 0;
        int current = target;
        while (current != -1 && length < MAX_VERTICES) {
            route[length] = current;
            length++;
            current = previous[current];
        }
        for (int i = length - 1; i >= 0; i--) {
            std::cout << names[route[i]];
            if (i > 0) {
                std::cout << " -> ";
            }
        }
    }

public:
    WeightedGraph(int vertices) {
        vertexCount = vertices;
        edgeCount = 0;
    }

    void addVertex(int index, std::string name) {
        if (index >= 0 && index < vertexCount) {
            names[index] = name;
        }
    }

    void addEdge(int from, int to, int weight) {
        if (edgeCount >= 100) {
            return;
        }
        edges[edgeCount].from = from;
        edges[edgeCount].to = to;
        edges[edgeCount].weight = weight;
        edgeCount++;
    }

    bool bellmanFord(int source) {
        int distance[MAX_VERTICES];
        int previous[MAX_VERTICES];
        for (int i = 0; i < vertexCount; i++) {
            distance[i] = INFINITY_VALUE;
            previous[i] = -1;
        }
        distance[source] = 0;

        for (int pass = 0; pass < vertexCount - 1; pass++) {
            bool changed = false;
            for (int i = 0; i < edgeCount; i++) {
                int from = edges[i].from;
                int to = edges[i].to;
                int weight = edges[i].weight;
                if (distance[from] != INFINITY_VALUE &&
                    distance[from] + weight < distance[to]) {
                    distance[to] = distance[from] + weight;
                    previous[to] = from;
                    changed = true;
                }
            }
            if (!changed) {
                std::cout << "Converged after " << (pass + 1) << " passes." << std::endl;
                break;
            }
        }

        for (int i = 0; i < edgeCount; i++) {
            int from = edges[i].from;
            int to = edges[i].to;
            int weight = edges[i].weight;
            if (distance[from] != INFINITY_VALUE &&
                distance[from] + weight < distance[to]) {
                std::cout << "Negative weight cycle detected." << std::endl;
                return false;
            }
        }

        std::cout << "Shortest distances from " << names[source] << ":" << std::endl;
        for (int i = 0; i < vertexCount; i++) {
            std::cout << "  " << names[i] << " : ";
            if (distance[i] == INFINITY_VALUE) {
                std::cout << "unreachable" << std::endl;
            } else {
                std::cout << distance[i] << "  path ";
                printPath(previous, i);
                std::cout << std::endl;
            }
        }
        return true;
    }
};

int main() {
    WeightedGraph graph(5);
    graph.addVertex(0, "A");
    graph.addVertex(1, "B");
    graph.addVertex(2, "C");
    graph.addVertex(3, "D");
    graph.addVertex(4, "E");

    graph.addEdge(0, 1, 6);
    graph.addEdge(0, 2, 7);
    graph.addEdge(1, 2, 8);
    graph.addEdge(1, 3, 5);
    graph.addEdge(1, 4, -4);
    graph.addEdge(2, 3, -3);
    graph.addEdge(2, 4, 9);
    graph.addEdge(3, 1, -2);
    graph.addEdge(4, 0, 2);
    graph.addEdge(4, 3, 7);

    graph.bellmanFord(0);

    std::cout << std::endl << "Graph with a negative cycle:" << std::endl;
    WeightedGraph negative(3);
    negative.addVertex(0, "X");
    negative.addVertex(1, "Y");
    negative.addVertex(2, "Z");
    negative.addEdge(0, 1, 1);
    negative.addEdge(1, 2, -2);
    negative.addEdge(2, 1, -2);
    negative.bellmanFord(0);

    system("pause");
    return 0;
}
