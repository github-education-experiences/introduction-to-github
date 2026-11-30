// KEYWORDS: bfs queue contents after every dequeue dist parent bfs tree non-tree edges level difference trace
#include <iostream>
#include <string>

const int MAX_VERTICES = 12;

class TraceGraph {
private:
    int matrix[MAX_VERTICES][MAX_VERTICES];
    std::string names[MAX_VERTICES];
    int count;

public:
    TraceGraph(int vertices) {
        count = (vertices > MAX_VERTICES) ? MAX_VERTICES : vertices;
        for (int i = 0; i < MAX_VERTICES; i++) {
            names[i] = "V" + std::to_string(i);
            for (int j = 0; j < MAX_VERTICES; j++) {
                matrix[i][j] = 0;
            }
        }
    }

    void setName(int index, std::string name) {
        if (index >= 0 && index < count) {
            names[index] = name;
        }
    }

    void addEdge(int from, int to) {
        if (from >= 0 && from < count && to >= 0 && to < count) {
            matrix[from][to] = 1;
            matrix[to][from] = 1;
        }
    }

    void printQueue(int queue[], int front, int rear) const {
        std::cout << "[ ";
        for (int i = front; i < rear; i++) {
            std::cout << names[queue[i]] << " ";
        }
        std::cout << "]";
    }

    void bfs(int start) {
        int queue[MAX_VERTICES];
        int front = 0;
        int rear = 0;
        int dist[MAX_VERTICES];
        int parent[MAX_VERTICES];
        bool seen[MAX_VERTICES];

        for (int i = 0; i < MAX_VERTICES; i++) {
            dist[i] = -1;
            parent[i] = -1;
            seen[i] = false;
        }

        seen[start] = true;
        dist[start] = 0;
        queue[rear] = start;
        rear++;

        std::cout << "Step 0  queue ";
        printQueue(queue, front, rear);
        std::cout << std::endl;

        int step = 0;
        while (front < rear) {
            int node = queue[front];
            front++;
            for (int next = 0; next < count; next++) {
                if (matrix[node][next] && !seen[next]) {
                    seen[next] = true;
                    dist[next] = dist[node] + 1;
                    parent[next] = node;
                    queue[rear] = next;
                    rear++;
                }
            }
            step++;
            std::cout << "Dequeue " << names[node] << "  queue ";
            printQueue(queue, front, rear);
            std::cout << "   dist=" << dist[node] << " parent=";
            if (parent[node] == -1) {
                std::cout << "-";
            } else {
                std::cout << names[parent[node]];
            }
            std::cout << std::endl;
        }

        std::cout << std::endl << "Final dist[] / parent[]:" << std::endl;
        for (int i = 0; i < count; i++) {
            std::cout << "  " << names[i] << "  dist " << dist[i] << "  parent ";
            if (parent[i] == -1) {
                std::cout << "-";
            } else {
                std::cout << names[parent[i]];
            }
            std::cout << std::endl;
        }

        std::cout << std::endl << "BFS tree edges: ";
        for (int i = 0; i < count; i++) {
            if (parent[i] != -1) {
                std::cout << names[parent[i]] << "-" << names[i] << " ";
            }
        }
        std::cout << std::endl;

        std::cout << "Non-tree edges and level difference:" << std::endl;
        for (int i = 0; i < count; i++) {
            for (int j = i + 1; j < count; j++) {
                if (!matrix[i][j]) {
                    continue;
                }
                if (parent[i] == j || parent[j] == i) {
                    continue;
                }
                int difference = dist[i] - dist[j];
                if (difference < 0) {
                    difference = -difference;
                }
                std::cout << "  " << names[i] << "-" << names[j]
                          << "  level difference " << difference << std::endl;
            }
        }
    }
};

int main() {
    TraceGraph graph(8);
    std::string labels[8] = {"A", "B", "C", "D", "E", "F", "G", "H"};
    for (int i = 0; i < 8; i++) {
        graph.setName(i, labels[i]);
    }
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

    std::cout << "BFS from A on G1 with the queue printed after every dequeue"
              << std::endl << std::endl;
    graph.bfs(0);

    system("pause");
    return 0;
}
