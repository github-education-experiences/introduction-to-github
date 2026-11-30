// KEYWORDS: weighted graph directed undirected adjacency list bfs dfs dijkstra shortest path parent prim mst minimum spanning tree network route
#include <iostream>
#include <string>

const int MAX_VERTICES = 100;
const int INFINITY_VALUE = 1000000;

struct AdjNode {
    int to;
    int weight;
    AdjNode* next;
    AdjNode(int target, int cost) {
        to = target;
        weight = cost;
        next = NULL;
    }
};

struct HeapItem {
    int vertex;
    int key;
};

class MinHeap {
private:
    HeapItem items[MAX_VERTICES * MAX_VERTICES / 10];
    int count;

    void swapItems(HeapItem& a, HeapItem& b) {
        HeapItem temp = a;
        a = b;
        b = temp;
    }

    void siftUp(int index) {
        while (index > 0) {
            int parent = (index - 1) / 2;
            if (items[parent].key <= items[index].key) {
                break;
            }
            swapItems(items[parent], items[index]);
            index = parent;
        }
    }

    void siftDown(int index) {
        while (true) {
            int left = 2 * index + 1;
            int right = 2 * index + 2;
            int smallest = index;
            if (left < count && items[left].key < items[smallest].key) {
                smallest = left;
            }
            if (right < count && items[right].key < items[smallest].key) {
                smallest = right;
            }
            if (smallest == index) {
                break;
            }
            swapItems(items[index], items[smallest]);
            index = smallest;
        }
    }

public:
    MinHeap() {
        count = 0;
    }

    bool isEmpty() const {
        return count == 0;
    }

    void push(int vertex, int key) {
        if (count >= MAX_VERTICES * MAX_VERTICES / 10) {
            return;
        }
        items[count].vertex = vertex;
        items[count].key = key;
        count++;
        siftUp(count - 1);
    }

    HeapItem pop() {
        HeapItem result;
        result.vertex = -1;
        result.key = INFINITY_VALUE;
        if (count == 0) {
            return result;
        }
        result = items[0];
        count--;
        if (count > 0) {
            items[0] = items[count];
            siftDown(0);
        }
        return result;
    }
};

class WeightedGraph {
private:
    AdjNode* heads[MAX_VERTICES];
    int vertexCount;
    bool directed;
    bool visited[MAX_VERTICES];

    void dfsVisit(int vertex) {
        visited[vertex] = true;
        std::cout << vertex << " ";
        AdjNode* current = heads[vertex];
        while (current != NULL) {
            if (!visited[current->to]) {
                dfsVisit(current->to);
            }
            current = current->next;
        }
    }

    void printPath(int parent[], int vertex) {
        int stack[MAX_VERTICES];
        int top = -1;
        int current = vertex;
        while (current != -1) {
            top++;
            stack[top] = current;
            current = parent[current];
        }
        while (top >= 0) {
            std::cout << stack[top];
            if (top > 0) {
                std::cout << " -> ";
            }
            top--;
        }
        std::cout << std::endl;
    }

public:
    WeightedGraph(int vertices, bool isDirected) {
        vertexCount = (vertices > MAX_VERTICES) ? MAX_VERTICES : vertices;
        directed = isDirected;
        for (int i = 0; i < MAX_VERTICES; i++) {
            heads[i] = NULL;
            visited[i] = false;
        }
    }

    ~WeightedGraph() {
        for (int i = 0; i < vertexCount; i++) {
            AdjNode* current = heads[i];
            while (current != NULL) {
                AdjNode* nextNode = current->next;
                delete current;
                current = nextNode;
            }
            heads[i] = NULL;
        }
    }

    void addEdge(int from, int to, int weight) {
        if (from < 0 || from >= vertexCount || to < 0 || to >= vertexCount) {
            return;
        }
        AdjNode* newNode = new AdjNode(to, weight);
        newNode->next = heads[from];
        heads[from] = newNode;
        if (!directed) {
            AdjNode* reverseNode = new AdjNode(from, weight);
            reverseNode->next = heads[to];
            heads[to] = reverseNode;
        }
    }

    int size() const {
        return vertexCount;
    }

    void display() const {
        std::cout << "Weighted adjacency list:" << std::endl;
        for (int i = 0; i < vertexCount; i++) {
            std::cout << "  " << i << " -> ";
            AdjNode* current = heads[i];
            while (current != NULL) {
                std::cout << current->to << "(" << current->weight << ") -> ";
                current = current->next;
            }
            std::cout << "NULL" << std::endl;
        }
    }

    void bfs(int start) {
        for (int i = 0; i < vertexCount; i++) {
            visited[i] = false;
        }
        int queue[MAX_VERTICES];
        int front = 0;
        int rear = 0;
        visited[start] = true;
        queue[rear] = start;
        rear++;
        std::cout << "BFS from " << start << ": ";
        while (front < rear) {
            int vertex = queue[front];
            front++;
            std::cout << vertex << " ";
            AdjNode* current = heads[vertex];
            while (current != NULL) {
                if (!visited[current->to]) {
                    visited[current->to] = true;
                    queue[rear] = current->to;
                    rear++;
                }
                current = current->next;
            }
        }
        std::cout << std::endl;
    }

    void dfs(int start) {
        for (int i = 0; i < vertexCount; i++) {
            visited[i] = false;
        }
        std::cout << "DFS from " << start << ": ";
        dfsVisit(start);
        std::cout << std::endl;
    }

    void dijkstra(int source, int destination) {
        int distance[MAX_VERTICES];
        int parent[MAX_VERTICES];
        bool finished[MAX_VERTICES];
        for (int i = 0; i < vertexCount; i++) {
            distance[i] = INFINITY_VALUE;
            parent[i] = -1;
            finished[i] = false;
        }
        distance[source] = 0;
        MinHeap heap;
        heap.push(source, 0);
        while (!heap.isEmpty()) {
            HeapItem item = heap.pop();
            int vertex = item.vertex;
            if (finished[vertex]) {
                continue;
            }
            finished[vertex] = true;
            AdjNode* current = heads[vertex];
            while (current != NULL) {
                int neighbor = current->to;
                if (!finished[neighbor] && distance[vertex] + current->weight < distance[neighbor]) {
                    distance[neighbor] = distance[vertex] + current->weight;
                    parent[neighbor] = vertex;
                    heap.push(neighbor, distance[neighbor]);
                }
                current = current->next;
            }
        }
        std::cout << "Dijkstra shortest distances from " << source << ":" << std::endl;
        for (int i = 0; i < vertexCount; i++) {
            std::cout << "  to " << i << " = ";
            if (distance[i] == INFINITY_VALUE) {
                std::cout << "unreachable" << std::endl;
            } else {
                std::cout << distance[i] << std::endl;
            }
        }
        if (destination >= 0 && destination < vertexCount && distance[destination] != INFINITY_VALUE) {
            std::cout << "Shortest path to " << destination << " (cost "
                      << distance[destination] << "): ";
            printPath(parent, destination);
        }
    }

    void prim() {
        int key[MAX_VERTICES];
        int parent[MAX_VERTICES];
        bool inTree[MAX_VERTICES];
        for (int i = 0; i < vertexCount; i++) {
            key[i] = INFINITY_VALUE;
            parent[i] = -1;
            inTree[i] = false;
        }
        MinHeap heap;
        key[0] = 0;
        heap.push(0, 0);
        int totalWeight = 0;
        while (!heap.isEmpty()) {
            HeapItem item = heap.pop();
            int vertex = item.vertex;
            if (inTree[vertex]) {
                continue;
            }
            inTree[vertex] = true;
            totalWeight += item.key;
            AdjNode* current = heads[vertex];
            while (current != NULL) {
                int neighbor = current->to;
                if (!inTree[neighbor] && current->weight < key[neighbor]) {
                    key[neighbor] = current->weight;
                    parent[neighbor] = vertex;
                    heap.push(neighbor, key[neighbor]);
                }
                current = current->next;
            }
        }
        std::cout << "Prim MST edges:" << std::endl;
        for (int i = 0; i < vertexCount; i++) {
            if (parent[i] != -1) {
                std::cout << "  " << parent[i] << " - " << i << " weight " << key[i] << std::endl;
            }
        }
        std::cout << "Total MST weight: " << totalWeight << std::endl;
    }
};

int main() {
    WeightedGraph network(6, true);
    network.addEdge(0, 1, 7);
    network.addEdge(0, 2, 9);
    network.addEdge(0, 5, 14);
    network.addEdge(1, 2, 10);
    network.addEdge(1, 3, 15);
    network.addEdge(2, 3, 11);
    network.addEdge(2, 5, 2);
    network.addEdge(3, 4, 6);
    network.addEdge(5, 4, 9);
    network.display();
    network.bfs(0);
    network.dfs(0);
    network.dijkstra(0, 4);
    std::cout << std::endl;

    WeightedGraph undirected(5, false);
    undirected.addEdge(0, 1, 2);
    undirected.addEdge(0, 3, 6);
    undirected.addEdge(1, 2, 3);
    undirected.addEdge(1, 3, 8);
    undirected.addEdge(1, 4, 5);
    undirected.addEdge(2, 4, 7);
    undirected.addEdge(3, 4, 9);
    std::cout << "Undirected network:" << std::endl;
    undirected.display();
    undirected.prim();
    undirected.dijkstra(0, 4);

    system("pause");
    return 0;
}
