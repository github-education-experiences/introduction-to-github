// KEYWORDS: dfs discovery finish time d/f edge classification tree back forward cross low link articulation point cut vertex
#include <iostream>
#include <string>

const int MAX_VERTICES = 15;

class DfsGraph {
private:
    int matrix[MAX_VERTICES][MAX_VERTICES];
    std::string names[MAX_VERTICES];
    int count;
    bool directed;
    int discovery[MAX_VERTICES];
    int finish[MAX_VERTICES];
    int parent[MAX_VERTICES];
    int low[MAX_VERTICES];
    int timer;
    char edgeType[MAX_VERTICES][MAX_VERTICES];

    void visit(int node) {
        timer++;
        discovery[node] = timer;
        low[node] = discovery[node];
        for (int next = 0; next < count; next++) {
            if (!matrix[node][next]) {
                continue;
            }
            if (discovery[next] == 0) {
                parent[next] = node;
                edgeType[node][next] = 'T';
                edgeType[next][node] = 'T';
                visit(next);
                if (low[next] < low[node]) {
                    low[node] = low[next];
                }
            } else if (next != parent[node]) {
                if (finish[next] == 0) {
                    edgeType[node][next] = 'B';
                    edgeType[next][node] = 'B';
                    if (discovery[next] < low[node]) {
                        low[node] = discovery[next];
                    }
                } else if (discovery[next] > discovery[node]) {
                    edgeType[node][next] = 'F';
                    edgeType[next][node] = 'F';
                } else {
                    edgeType[node][next] = 'C';
                    edgeType[next][node] = 'C';
                }
            }
        }
        timer++;
        finish[node] = timer;
    }

public:
    DfsGraph(int vertices, bool isDirected) {
        count = (vertices > MAX_VERTICES) ? MAX_VERTICES : vertices;
        directed = isDirected;
        for (int i = 0; i < MAX_VERTICES; i++) {
            names[i] = "V" + std::to_string(i);
            discovery[i] = 0;
            finish[i] = 0;
            parent[i] = -1;
            low[i] = 0;
            for (int j = 0; j < MAX_VERTICES; j++) {
                matrix[i][j] = 0;
                edgeType[i][j] = ' ';
            }
        }
        timer = 0;
    }

    void setName(int index, std::string name) {
        if (index >= 0 && index < count) {
            names[index] = name;
        }
    }

    void addEdge(int from, int to) {
        if (from >= 0 && from < count && to >= 0 && to < count) {
            matrix[from][to] = 1;
            if (!directed) {
                matrix[to][from] = 1;
            }
        }
    }

    void run(int start) {
        timer = 0;
        for (int i = 0; i < count; i++) {
            discovery[i] = 0;
            finish[i] = 0;
            parent[i] = -1;
            low[i] = 0;
        }
        visit(start);
        for (int i = 0; i < count; i++) {
            if (discovery[i] == 0) {
                visit(i);
            }
        }
    }

    void showTimes() const {
        std::cout << "vertex   d/f        low" << std::endl;
        for (int i = 0; i < count; i++) {
            std::cout << "  " << names[i] << "      " << discovery[i] << "/"
                      << finish[i] << "      " << low[i] << std::endl;
        }
    }

    void showTree() const {
        std::cout << "Tree edges  : ";
        for (int i = 0; i < count; i++) {
            if (parent[i] != -1) {
                std::cout << names[parent[i]] << "-" << names[i] << " ";
            }
        }
        std::cout << std::endl;
        std::cout << "Other edges :" << std::endl;
        for (int i = 0; i < count; i++) {
            for (int j = 0; j < count; j++) {
                if (!matrix[i][j] || edgeType[i][j] == 'T' || edgeType[i][j] == ' ') {
                    continue;
                }
                if (directed || i < j) {
                    std::cout << "  " << names[i] << " -> " << names[j] << "  ";
                    if (edgeType[i][j] == 'B') {
                        std::cout << "back edge (cycle)";
                    } else if (edgeType[i][j] == 'F') {
                        std::cout << "forward edge";
                    } else {
                        std::cout << "cross edge";
                    }
                    std::cout << std::endl;
                }
            }
        }
    }

    void articulationPoints() const {
        std::cout << "Articulation points:" << std::endl;
        bool any = false;
        for (int node = 0; node < count; node++) {
            int children = 0;
            for (int i = 0; i < count; i++) {
                if (parent[i] == node) {
                    children++;
                }
            }
            bool isCut = false;
            if (parent[node] == -1 && children > 1) {
                isCut = true;
            }
            if (parent[node] != -1) {
                for (int next = 0; next < count; next++) {
                    if (parent[next] == node && low[next] >= discovery[node]) {
                        isCut = true;
                    }
                }
            }
            if (isCut) {
                std::cout << "  " << names[node] << "  (root with " << children
                          << " children / low child >= discovery)" << std::endl;
                any = true;
            }
        }
        if (!any) {
            std::cout << "  none - the graph is biconnected" << std::endl;
        }
    }
};

int main() {
    DfsGraph g1(8, false);
    std::string labels[8] = {"A", "B", "C", "D", "E", "F", "G", "H"};
    for (int i = 0; i < 8; i++) {
        g1.setName(i, labels[i]);
    }
    g1.addEdge(0, 1);
    g1.addEdge(0, 2);
    g1.addEdge(0, 3);
    g1.addEdge(1, 4);
    g1.addEdge(1, 5);
    g1.addEdge(2, 3);
    g1.addEdge(2, 5);
    g1.addEdge(3, 6);
    g1.addEdge(4, 7);
    g1.addEdge(5, 6);
    g1.addEdge(5, 7);
    g1.addEdge(6, 7);

    std::cout << "Recursive DFS on G1 from A (neighbours alphabetical)" << std::endl;
    g1.run(0);
    g1.showTimes();
    std::cout << std::endl;
    g1.showTree();
    std::cout << std::endl;
    g1.articulationPoints();

    std::cout << std::endl << "Directed graph G2 from vertex 1:" << std::endl;
    DfsGraph g2(8, true);
    for (int i = 0; i < 8; i++) {
        g2.setName(i, std::to_string(i + 1));
    }
    g2.addEdge(0, 1);
    g2.addEdge(0, 2);
    g2.addEdge(1, 3);
    g2.addEdge(2, 3);
    g2.addEdge(2, 5);
    g2.addEdge(3, 4);
    g2.addEdge(4, 1);
    g2.addEdge(4, 5);
    g2.addEdge(5, 6);
    g2.addEdge(6, 7);
    g2.addEdge(7, 5);
    g2.run(0);
    g2.showTimes();
    std::cout << std::endl;
    g2.showTree();

    system("pause");
    return 0;
}
