// KEYWORDS: graph adjacency matrix representation bfs dfs connected components degree directed undirected traversal
#include <iostream>
#include <string>

const int MAX_VERTICES = 20;

class MatrixGraph {
private:
    int matrix[MAX_VERTICES][MAX_VERTICES];
    std::string names[MAX_VERTICES];
    int vertexCount;
    bool directed;
    bool visited[MAX_VERTICES];

    void dfsVisit(int vertex) {
        visited[vertex] = true;
        std::cout << names[vertex] << " ";
        for (int next = 0; next < vertexCount; next++) {
            if (matrix[vertex][next] != 0 && !visited[next]) {
                dfsVisit(next);
            }
        }
    }

public:
    MatrixGraph(int vertices, bool isDirected) {
        vertexCount = (vertices > MAX_VERTICES) ? MAX_VERTICES : vertices;
        directed = isDirected;
        for (int i = 0; i < MAX_VERTICES; i++) {
            visited[i] = false;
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

    void addEdge(int from, int to, int weight) {
        if (from < 0 || from >= vertexCount || to < 0 || to >= vertexCount) {
            return;
        }
        matrix[from][to] = weight;
        if (!directed) {
            matrix[to][from] = weight;
        }
    }

    void displayMatrix() const {
        std::cout << "Adjacency matrix:" << std::endl;
        std::cout << "     ";
        for (int i = 0; i < vertexCount; i++) {
            std::cout << names[i] << " ";
        }
        std::cout << std::endl;
        for (int i = 0; i < vertexCount; i++) {
            std::cout << names[i] << "  ";
            for (int j = 0; j < vertexCount; j++) {
                std::cout << " " << matrix[i][j] << " ";
            }
            std::cout << std::endl;
        }
    }

    void bfs(int start) {
        bool seen[MAX_VERTICES];
        for (int i = 0; i < MAX_VERTICES; i++) {
            seen[i] = false;
        }
        int queue[MAX_VERTICES];
        int front = 0;
        int rear = 0;
        seen[start] = true;
        queue[rear] = start;
        rear++;
        std::cout << "BFS from " << names[start] << ": ";
        while (front < rear) {
            int vertex = queue[front];
            front++;
            std::cout << names[vertex] << " ";
            for (int next = 0; next < vertexCount; next++) {
                if (matrix[vertex][next] != 0 && !seen[next]) {
                    seen[next] = true;
                    queue[rear] = next;
                    rear++;
                }
            }
        }
        std::cout << std::endl;
    }

    void dfs(int start) {
        for (int i = 0; i < MAX_VERTICES; i++) {
            visited[i] = false;
        }
        std::cout << "DFS from " << names[start] << ": ";
        dfsVisit(start);
        std::cout << std::endl;
    }

    int degree(int vertex) const {
        int total = 0;
        for (int i = 0; i < vertexCount; i++) {
            if (matrix[vertex][i] != 0) {
                total++;
            }
        }
        return total;
    }

    int inDegree(int vertex) const {
        int total = 0;
        for (int i = 0; i < vertexCount; i++) {
            if (matrix[i][vertex] != 0) {
                total++;
            }
        }
        return total;
    }

    int connectedComponents() {
        int components = 0;
        for (int i = 0; i < MAX_VERTICES; i++) {
            visited[i] = false;
        }
        for (int i = 0; i < vertexCount; i++) {
            if (!visited[i]) {
                components++;
                std::cout << "Component " << components << ": ";
                dfsVisit(i);
                std::cout << std::endl;
            }
        }
        return components;
    }

    int edgeCount() const {
        int total = 0;
        for (int i = 0; i < vertexCount; i++) {
            for (int j = 0; j < vertexCount; j++) {
                if (matrix[i][j] != 0) {
                    total++;
                }
            }
        }
        return directed ? total : total / 2;
    }
};

int main() {
    MatrixGraph graph(5, false);
    graph.addVertex(0, "A");
    graph.addVertex(1, "B");
    graph.addVertex(2, "C");
    graph.addVertex(3, "D");
    graph.addVertex(4, "E");

    graph.addEdge(0, 1, 1);
    graph.addEdge(0, 2, 1);
    graph.addEdge(1, 3, 1);
    graph.addEdge(3, 4, 1);

    graph.displayMatrix();
    graph.bfs(0);
    graph.dfs(0);

    std::cout << "Degree of A: " << graph.degree(0) << std::endl;
    std::cout << "In-degree of D: " << graph.inDegree(3) << std::endl;
    std::cout << "Total edges: " << graph.edgeCount() << std::endl;
    std::cout << "Connected components: " << graph.connectedComponents() << std::endl;

    std::cout << std::endl;
    MatrixGraph directedGraph(4, true);
    directedGraph.addVertex(0, "P");
    directedGraph.addVertex(1, "Q");
    directedGraph.addVertex(2, "R");
    directedGraph.addVertex(3, "S");
    directedGraph.addEdge(0, 1, 1);
    directedGraph.addEdge(1, 2, 1);
    directedGraph.addEdge(3, 3, 1);
    directedGraph.displayMatrix();
    directedGraph.bfs(0);
    std::cout << "Connected components: "
              << directedGraph.connectedComponents() << std::endl;

    system("pause");
    return 0;
}
