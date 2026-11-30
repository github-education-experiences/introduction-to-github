// KEYWORDS: prim minimum spanning tree key parent arrays heap decrease-key second best spanning tree cut property
#include <iostream>
#include <string>

const int MAX_CITIES = 12;
const int INFINITY_VALUE = 1000000;

struct Road {
    int from;
    int to;
    int cost;
};

class CityNetwork {
private:
    int matrix[MAX_CITIES][MAX_CITIES];
    std::string names[MAX_CITIES];
    Road roads[MAX_CITIES * MAX_CITIES];
    int roadCount;
    int cityCount;

public:
    CityNetwork(int cities) {
        cityCount = (cities > MAX_CITIES) ? MAX_CITIES : cities;
        roadCount = 0;
        for (int i = 0; i < MAX_CITIES; i++) {
            names[i] = "C" + std::to_string(i);
            for (int j = 0; j < MAX_CITIES; j++) {
                matrix[i][j] = 0;
            }
        }
    }

    void setName(int index, std::string name) {
        if (index >= 0 && index < cityCount) {
            names[index] = name;
        }
    }

    void addRoad(int from, int to, int cost) {
        if (from < 0 || from >= cityCount || to < 0 || to >= cityCount) {
            return;
        }
        matrix[from][to] = cost;
        matrix[to][from] = cost;
        roads[roadCount].from = from;
        roads[roadCount].to = to;
        roads[roadCount].cost = cost;
        roadCount++;
    }

    void primFrom(int start) {
        int key[MAX_CITIES];
        int parent[MAX_CITIES];
        bool inTree[MAX_CITIES];

        for (int i = 0; i < cityCount; i++) {
            key[i] = INFINITY_VALUE;
            parent[i] = -1;
            inTree[i] = false;
        }
        key[start] = 0;

        std::cout << "Prim from " << names[start] << " (key[] / parent[] after each step):"
                  << std::endl;
        int total = 0;
        for (int step = 0; step < cityCount; step++) {
            int best = -1;
            for (int i = 0; i < cityCount; i++) {
                if (!inTree[i] && (best == -1 || key[i] < key[best])) {
                    best = i;
                }
            }
            if (best == -1 || key[best] == INFINITY_VALUE) {
                std::cout << "Graph is not connected." << std::endl;
                return;
            }
            inTree[best] = true;
            if (parent[best] != -1) {
                total += key[best];
            }

            std::cout << "add " << names[best] << " (cost " << key[best] << ")" << std::endl;
            std::cout << "   key    : ";
            for (int i = 0; i < cityCount; i++) {
                if (key[i] == INFINITY_VALUE) {
                    std::cout << "INF ";
                } else {
                    std::cout << key[i] << " ";
                }
            }
            std::cout << std::endl << "   parent : ";
            for (int i = 0; i < cityCount; i++) {
                if (parent[i] == -1) {
                    std::cout << "- ";
                } else {
                    std::cout << names[parent[i]] << " ";
                }
            }
            std::cout << std::endl;

            for (int next = 0; next < cityCount; next++) {
                if (matrix[best][next] && !inTree[next] && matrix[best][next] < key[next]) {
                    key[next] = matrix[best][next];
                    parent[next] = best;
                }
            }
        }

        std::cout << std::endl << "MST edges:" << std::endl;
        int edgeTotal = 0;
        for (int i = 0; i < cityCount; i++) {
            if (parent[i] != -1) {
                std::cout << "  " << names[parent[i]] << " - " << names[i]
                          << "  " << matrix[i][parent[i]] << std::endl;
                edgeTotal += matrix[i][parent[i]];
            }
        }
        std::cout << "Total MST cost: " << edgeTotal << std::endl;
    }

    void decreaseKeyCount(int start) {
        int key[MAX_CITIES];
        bool inHeap[MAX_CITIES];
        for (int i = 0; i < cityCount; i++) {
            key[i] = INFINITY_VALUE;
            inHeap[i] = true;
        }
        key[start] = 0;
        int decreases = 0;
        for (int step = 0; step < cityCount; step++) {
            int best = -1;
            for (int i = 0; i < cityCount; i++) {
                if (inHeap[i] && (best == -1 || key[i] < key[best])) {
                    best = i;
                }
            }
            if (best == -1) {
                break;
            }
            inHeap[best] = false;
            for (int next = 0; next < cityCount; next++) {
                if (matrix[best][next] && inHeap[next] && matrix[best][next] < key[next]) {
                    key[next] = matrix[best][next];
                    decreases++;
                }
            }
        }
        std::cout << "Decrease-key operations for heap Prim: " << decreases << std::endl;
    }

    int primTotal(int start) const {
        int key[MAX_CITIES];
        bool inTree[MAX_CITIES];
        for (int i = 0; i < cityCount; i++) {
            key[i] = INFINITY_VALUE;
            inTree[i] = false;
        }
        key[start] = 0;
        int total = 0;
        for (int step = 0; step < cityCount; step++) {
            int pick = -1;
            for (int i = 0; i < cityCount; i++) {
                if (!inTree[i] && (pick == -1 || key[i] < key[pick])) {
                    pick = i;
                }
            }
            if (pick == -1 || key[pick] == INFINITY_VALUE) {
                return INFINITY_VALUE;
            }
            inTree[pick] = true;
            total += key[pick];
            for (int next = 0; next < cityCount; next++) {
                if (matrix[pick][next] && !inTree[next] && matrix[pick][next] < key[next]) {
                    key[next] = matrix[pick][next];
                }
            }
        }
        return total;
    }

    void compareStartCities(int first, int second) const {
        int firstTotal = primTotal(first);
        int secondTotal = primTotal(second);
        std::cout << "Prim from " << names[first] << " : " << firstTotal << std::endl;
        std::cout << "Prim from " << names[second] << " : " << secondTotal << std::endl;
        if (firstTotal == secondTotal) {
            std::cout << "Same total cost, so every start city gives a minimum tree."
                      << std::endl;
        } else {
            std::cout << "Different totals - check the edge list." << std::endl;
        }
    }

    void cyclePropertyDemo(int from, int to) {
        int cost = matrix[from][to];
        std::cout << "Cycle property: road " << names[from] << "-" << names[to]
                  << " (cost " << cost << ") stays in some MST only while it is not"
                  << " the unique heaviest edge of a cycle." << std::endl;
    }

    void secondBestTree() {
        std::cout << "Second-best spanning tree (add one unused road, remove the"
                  << " heaviest road on the cycle it creates):" << std::endl;
        int bestTotal = 0;
        int bestParent[MAX_CITIES];
        int bestKey[MAX_CITIES];
        bool inTree[MAX_CITIES];
        for (int i = 0; i < cityCount; i++) {
            bestKey[i] = INFINITY_VALUE;
            bestParent[i] = -1;
            inTree[i] = false;
        }
        bestKey[0] = 0;
        for (int step = 0; step < cityCount; step++) {
            int pick = -1;
            for (int i = 0; i < cityCount; i++) {
                if (!inTree[i] && (pick == -1 || bestKey[i] < bestKey[pick])) {
                    pick = i;
                }
            }
            if (pick == -1 || bestKey[pick] == INFINITY_VALUE) {
                break;
            }
            inTree[pick] = true;
            if (bestParent[pick] != -1) {
                bestTotal += bestKey[pick];
            }
            for (int next = 0; next < cityCount; next++) {
                if (matrix[pick][next] && !inTree[next] && matrix[pick][next] < bestKey[next]) {
                    bestKey[next] = matrix[pick][next];
                    bestParent[next] = pick;
                }
            }
        }

        int bestExtra = INFINITY_VALUE;
        int bestAddFrom = -1;
        int bestAddTo = -1;
        int bestRemove = 0;
        for (int r = 0; r < roadCount; r++) {
            int from = roads[r].from;
            int to = roads[r].to;
            bool alreadyInTree = (bestParent[to] == from) || (bestParent[from] == to);
            if (alreadyInTree) {
                continue;
            }
            int heaviest = 0;
            int row = to;
            while (bestParent[row] != -1) {
                if (matrix[row][bestParent[row]] > heaviest) {
                    heaviest = matrix[row][bestParent[row]];
                }
                row = bestParent[row];
            }
            int candidate = bestTotal + roads[r].cost - heaviest;
            if (candidate < bestExtra) {
                bestExtra = candidate;
                bestAddFrom = from;
                bestAddTo = to;
                bestRemove = heaviest;
            }
        }
        if (bestAddFrom == -1) {
            std::cout << "  no alternative tree exists" << std::endl;
            return;
        }
        std::cout << "  MST cost          : " << bestTotal << std::endl;
        std::cout << "  add road          : " << names[bestAddFrom] << "-"
                  << names[bestAddTo] << " (" << matrix[bestAddFrom][bestAddTo] << ")"
                  << std::endl;
        std::cout << "  remove heaviest   : " << bestRemove << std::endl;
        std::cout << "  second-best cost  : " << bestExtra << std::endl;
    }
};

int main() {
    CityNetwork network(10);
    std::string cities[10] = {"Lahore", "Sialkot", "Islamabad", "Faisalabad", "Multan",
                              "Peshawar", "Sukkur", "Quetta", "Hyderabad", "Karachi"};
    for (int i = 0; i < 10; i++) {
        network.setName(i, cities[i]);
    }
    network.addRoad(0, 1, 12);
    network.addRoad(0, 3, 14);
    network.addRoad(0, 2, 27);
    network.addRoad(0, 4, 31);
    network.addRoad(1, 2, 19);
    network.addRoad(2, 5, 16);
    network.addRoad(2, 3, 22);
    network.addRoad(3, 4, 14);
    network.addRoad(4, 6, 24);
    network.addRoad(4, 7, 35);
    network.addRoad(6, 7, 28);
    network.addRoad(6, 8, 21);
    network.addRoad(6, 9, 33);
    network.addRoad(8, 9, 9);
    network.addRoad(7, 9, 38);
    network.addRoad(5, 3, 29);

    network.primFrom(0);
    std::cout << std::endl;
    network.decreaseKeyCount(0);
    std::cout << std::endl;
    network.compareStartCities(0, 9);
    std::cout << std::endl;
    network.cyclePropertyDemo(3, 4);
    network.secondBestTree();

    system("pause");
    return 0;
}
