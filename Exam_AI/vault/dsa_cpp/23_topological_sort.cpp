// KEYWORDS: topological sort dag kahn algorithm indegree queue course scheduling dependency order directed acyclic graph
#include <iostream>
#include <string>

const int MAX_VERTICES = 20;

class DagGraph {
private:
    int matrix[MAX_VERTICES][MAX_VERTICES];
    std::string names[MAX_VERTICES];
    int vertexCount;

public:
    DagGraph(int vertices) {
        vertexCount = (vertices > MAX_VERTICES) ? MAX_VERTICES : vertices;
        for (int i = 0; i < MAX_VERTICES; i++) {
            for (int j = 0; j < MAX_VERTICES; j++) {
                matrix[i][j] = 0;
            }
        }
    }

    void addVertex(int index, std::string name) {
        if (index >= 0 && index < vertexCount) {
            names[index] = name;
        }
    }

    void addEdge(int from, int to) {
        if (from >= 0 && from < vertexCount && to >= 0 && to < vertexCount) {
            matrix[from][to] = 1;
        }
    }

    void display() const {
        std::cout << "Dependencies:" << std::endl;
        for (int i = 0; i < vertexCount; i++) {
            std::cout << "  " << names[i] << " -> ";
            for (int j = 0; j < vertexCount; j++) {
                if (matrix[i][j]) {
                    std::cout << names[j] << " ";
                }
            }
            std::cout << std::endl;
        }
    }

    bool kahnTopologicalSort(int order[]) {
        int indegree[MAX_VERTICES];
        for (int i = 0; i < MAX_VERTICES; i++) {
            indegree[i] = 0;
        }
        for (int i = 0; i < vertexCount; i++) {
            for (int j = 0; j < vertexCount; j++) {
                if (matrix[i][j]) {
                    indegree[j]++;
                }
            }
        }
        int queue[MAX_VERTICES];
        int front = 0;
        int rear = 0;
        for (int i = 0; i < vertexCount; i++) {
            if (indegree[i] == 0) {
                queue[rear] = i;
                rear++;
            }
        }
        int count = 0;
        while (front < rear) {
            int vertex = queue[front];
            front++;
            order[count] = vertex;
            count++;
            for (int next = 0; next < vertexCount; next++) {
                if (matrix[vertex][next]) {
                    indegree[next]--;
                    if (indegree[next] == 0) {
                        queue[rear] = next;
                        rear++;
                    }
                }
            }
        }
        return count == vertexCount;
    }

    void dfsTopologicalSort(int order[], int& position, bool visited[], int vertex) {
        visited[vertex] = true;
        for (int next = 0; next < vertexCount; next++) {
            if (matrix[vertex][next] && !visited[next]) {
                dfsTopologicalSort(order, position, visited, next);
            }
        }
        order[position] = vertex;
        position++;
    }

    bool dfsOrder(int order[]) {
        bool visited[MAX_VERTICES];
        for (int i = 0; i < MAX_VERTICES; i++) {
            visited[i] = false;
        }
        int position = 0;
        for (int i = 0; i < vertexCount; i++) {
            if (!visited[i]) {
                dfsTopologicalSort(order, position, visited, i);
            }
        }
        for (int i = 0; i < position / 2; i++) {
            int temporary = order[i];
            order[i] = order[position - 1 - i];
            order[position - 1 - i] = temporary;
        }
        return position == vertexCount;
    }
};

int main() {
    DagGraph graph(6);
    graph.addVertex(0, "C1");
    graph.addVertex(1, "C2");
    graph.addVertex(2, "C3");
    graph.addVertex(3, "C4");
    graph.addVertex(4, "C5");
    graph.addVertex(5, "C6");

    graph.addEdge(0, 1);
    graph.addEdge(0, 2);
    graph.addEdge(1, 3);
    graph.addEdge(2, 3);
    graph.addEdge(3, 4);
    graph.addEdge(4, 5);

    graph.display();
    int order[MAX_VERTICES];

    std::cout << std::endl;
    if (graph.kahnTopologicalSort(order)) {
        std::cout << "Kahn order (BFS based): ";
        for (int i = 0; i < 6; i++) {
            std::cout << order[i] << " ";
        }
        std::cout << std::endl;
    } else {
        std::cout << "Graph has a cycle, no topological order exists." << std::endl;
    }

    std::cout << "Kahn order (DFS based): ";
    if (graph.dfsOrder(order)) {
        for (int i = 0; i < 6; i++) {
            std::cout << order[i] << " ";
        }
        std::cout << std::endl;
    } else {
        std::cout << "cycle found" << std::endl;
    }

    DagGraph cyclic(3);
    cyclic.addVertex(0, "X");
    cyclic.addVertex(1, "Y");
    cyclic.addVertex(2, "Z");
    cyclic.addEdge(0, 1);
    cyclic.addEdge(1, 2);
    cyclic.addEdge(2, 0);
    std::cout << std::endl << "Cyclic graph test:" << std::endl;
    if (cyclic.kahnTopologicalSort(order)) {
        std::cout << "order exists" << std::endl;
    } else {
        std::cout << "No topological order: the graph contains a cycle." << std::endl;
    }

    system("pause");
    return 0;
}
