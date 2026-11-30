// KEYWORDS: adjacency matrix powers walks m2 m3 path counting triangle trace degree in-degree out-degree transpose representation memory
#include <iostream>
#include <string>

const int MAX_VERTICES = 10;

class MatrixGraph {
private:
    int matrix[MAX_VERTICES][MAX_VERTICES];
    std::string names[MAX_VERTICES];
    int count;

public:
    MatrixGraph(int vertices) {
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

    void addDirectedEdge(int from, int to) {
        if (from >= 0 && from < count && to >= 0 && to < count) {
            matrix[from][to] = 1;
        }
    }

    void display() const {
        std::cout << "      ";
        for (int j = 0; j < count; j++) {
            std::cout << names[j] << " ";
        }
        std::cout << std::endl;
        for (int i = 0; i < count; i++) {
            std::cout << names[i] << "   ";
            for (int j = 0; j < count; j++) {
                std::cout << " " << matrix[i][j] << " ";
            }
            std::cout << std::endl;
        }
    }

    void multiply(const int first[][MAX_VERTICES],
                  const int second[][MAX_VERTICES],
                  int result[][MAX_VERTICES]) const {
        for (int i = 0; i < count; i++) {
            for (int j = 0; j < count; j++) {
                result[i][j] = 0;
                for (int k = 0; k < count; k++) {
                    result[i][j] += first[i][k] * second[k][j];
                }
            }
        }
    }

    void showPower(int power) const {
        int current[MAX_VERTICES][MAX_VERTICES];
        int next[MAX_VERTICES][MAX_VERTICES];
        for (int i = 0; i < count; i++) {
            for (int j = 0; j < count; j++) {
                current[i][j] = matrix[i][j];
            }
        }
        for (int step = 2; step <= power; step++) {
            multiply(current, matrix, next);
            for (int i = 0; i < count; i++) {
                for (int j = 0; j < count; j++) {
                    current[i][j] = next[i][j];
                }
            }
        }
        std::cout << "M^" << power << " (walks of length " << power << "):" << std::endl;
        std::cout << "      ";
        for (int j = 0; j < count; j++) {
            std::cout << names[j] << " ";
        }
        std::cout << std::endl;
        for (int i = 0; i < count; i++) {
            std::cout << names[i] << "   ";
            for (int j = 0; j < count; j++) {
                std::cout << " " << current[i][j] << " ";
            }
            std::cout << std::endl;
        }
    }

    int walksOfLength(int from, int to, int length) const {
        int current[MAX_VERTICES][MAX_VERTICES];
        int next[MAX_VERTICES][MAX_VERTICES];
        for (int i = 0; i < count; i++) {
            for (int j = 0; j < count; j++) {
                current[i][j] = matrix[i][j];
            }
        }
        for (int step = 2; step <= length; step++) {
            multiply(current, matrix, next);
            for (int i = 0; i < count; i++) {
                for (int j = 0; j < count; j++) {
                    current[i][j] = next[i][j];
                }
            }
        }
        return current[from][to];
    }

    int triangleCount() const {
        int square[MAX_VERTICES][MAX_VERTICES];
        int cube[MAX_VERTICES][MAX_VERTICES];
        multiply(matrix, matrix, square);
        multiply(square, matrix, cube);
        int trace = 0;
        for (int i = 0; i < count; i++) {
            trace += cube[i][i];
        }
        return trace / 6;
    }

    void degrees() const {
        for (int i = 0; i < count; i++) {
            int outDegree = 0;
            int inDegree = 0;
            for (int j = 0; j < count; j++) {
                outDegree += matrix[i][j];
                inDegree += matrix[j][i];
            }
            std::cout << "  " << names[i] << "  row sum (out) " << outDegree
                      << "   column sum (in) " << inDegree << std::endl;
        }
    }

    void showTranspose() const {
        std::cout << "Transpose adjacency list (edges reversed):" << std::endl;
        for (int i = 0; i < count; i++) {
            std::cout << "  " << names[i] << " -> ";
            bool any = false;
            for (int j = 0; j < count; j++) {
                if (matrix[j][i]) {
                    std::cout << names[j] << " ";
                    any = true;
                }
            }
            if (!any) {
                std::cout << "none";
            }
            std::cout << std::endl;
        }
    }

    void memoryCompare(int edges) const {
        long long matrixCells = (long long)count * count;
        long long listCells = 2LL * edges + count;
        std::cout << "Undirected memory: matrix " << matrixCells
                  << " cells, adjacency list " << listCells << " cells" << std::endl;
    }
};

int main() {
    MatrixGraph directed(4);
    directed.setName(0, "P");
    directed.setName(1, "Q");
    directed.setName(2, "R");
    directed.setName(3, "S");
    directed.addDirectedEdge(0, 1);
    directed.addDirectedEdge(0, 2);
    directed.addDirectedEdge(1, 2);
    directed.addDirectedEdge(1, 3);
    directed.addDirectedEdge(2, 3);
    directed.addDirectedEdge(3, 0);

    std::cout << "G5 adjacency matrix (P,Q,R,S):" << std::endl;
    directed.display();
    directed.showPower(2);
    directed.showPower(3);
    std::cout << "Walks of length 3 from P to S: "
              << directed.walksOfLength(0, 3, 3) << std::endl;
    std::cout << std::endl << "In/out degrees:" << std::endl;
    directed.degrees();
    std::cout << std::endl;
    directed.showTranspose();

    std::cout << std::endl;
    MatrixGraph undirected(8);
    std::string labels[8] = {"A", "B", "C", "D", "E", "F", "G", "H"};
    for (int i = 0; i < 8; i++) {
        undirected.setName(i, labels[i]);
    }
    undirected.addEdge(0, 1);
    undirected.addEdge(0, 2);
    undirected.addEdge(0, 3);
    undirected.addEdge(1, 4);
    undirected.addEdge(1, 5);
    undirected.addEdge(2, 3);
    undirected.addEdge(2, 5);
    undirected.addEdge(3, 6);
    undirected.addEdge(4, 7);
    undirected.addEdge(5, 6);
    undirected.addEdge(5, 7);
    undirected.addEdge(6, 7);

    std::cout << "G1 adjacency matrix:" << std::endl;
    undirected.display();
    std::cout << "Triangles in G1 (trace(A^3)/6): "
              << undirected.triangleCount() << std::endl;
    undirected.memoryCompare(12);

    system("pause");
    return 0;
}
