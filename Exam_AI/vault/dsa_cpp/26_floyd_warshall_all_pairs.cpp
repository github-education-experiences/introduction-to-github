// KEYWORDS: floyd warshall all pairs shortest path transitive closure distance matrix dynamic programming graph
#include <iostream>
#include <string>

const int MAX_VERTICES = 15;
const int INFINITY_VALUE = 1000000;

class AllPairsGraph {
private:
    int distance[MAX_VERTICES][MAX_VERTICES];
    std::string names[MAX_VERTICES];
    int vertexCount;

public:
    AllPairsGraph(int vertices) {
        vertexCount = (vertices > MAX_VERTICES) ? MAX_VERTICES : vertices;
        for (int i = 0; i < MAX_VERTICES; i++) {
            for (int j = 0; j < MAX_VERTICES; j++) {
                distance[i][j] = (i == j) ? 0 : INFINITY_VALUE;
            }
        }
    }

    void addVertex(int index, std::string name) {
        if (index >= 0 && index < vertexCount) {
            names[index] = name;
        }
    }

    void addEdge(int from, int to, int weight) {
        if (from >= 0 && from < vertexCount && to >= 0 && to < vertexCount) {
            distance[from][to] = weight;
        }
    }

    void computeAllPairs() {
        for (int middle = 0; middle < vertexCount; middle++) {
            for (int from = 0; from < vertexCount; from++) {
                for (int to = 0; to < vertexCount; to++) {
                    if (distance[from][middle] != INFINITY_VALUE &&
                        distance[middle][to] != INFINITY_VALUE &&
                        distance[from][middle] + distance[middle][to] < distance[from][to]) {
                        distance[from][to] = distance[from][middle] + distance[middle][to];
                    }
                }
            }
        }
    }

    void display() const {
        std::cout << "All pairs shortest path matrix:" << std::endl;
        std::cout << "      ";
        for (int i = 0; i < vertexCount; i++) {
            std::cout << names[i] << "\t";
        }
        std::cout << std::endl;
        for (int i = 0; i < vertexCount; i++) {
            std::cout << names[i] << "\t";
            for (int j = 0; j < vertexCount; j++) {
                if (distance[i][j] == INFINITY_VALUE) {
                    std::cout << "INF\t";
                } else {
                    std::cout << distance[i][j] << "\t";
                }
            }
            std::cout << std::endl;
        }
    }

    int diameter() const {
        int maximum = 0;
        for (int i = 0; i < vertexCount; i++) {
            for (int j = 0; j < vertexCount; j++) {
                if (distance[i][j] != INFINITY_VALUE && distance[i][j] > maximum) {
                    maximum = distance[i][j];
                }
            }
        }
        return maximum;
    }

    void transitiveClosure() const {
        std::cout << "Transitive closure (1 = reachable):" << std::endl;
        for (int i = 0; i < vertexCount; i++) {
            for (int j = 0; j < vertexCount; j++) {
                std::cout << ((distance[i][j] != INFINITY_VALUE) ? 1 : 0) << " ";
            }
            std::cout << std::endl;
        }
    }
};

int main() {
    AllPairsGraph graph(4);
    graph.addVertex(0, "A");
    graph.addVertex(1, "B");
    graph.addVertex(2, "C");
    graph.addVertex(3, "D");

    graph.addEdge(0, 1, 3);
    graph.addEdge(0, 2, 8);
    graph.addEdge(1, 2, 2);
    graph.addEdge(2, 3, 1);
    graph.addEdge(3, 0, 4);

    graph.computeAllPairs();
    graph.display();
    std::cout << "Graph diameter: " << graph.diameter() << std::endl;
    std::cout << std::endl;
    graph.transitiveClosure();

    system("pause");
    return 0;
}
