// KEYWORDS: hashing linear probing quadratic probing double hashing rehashing collision resolution open addressing probing
#include <iostream>
#include <string>

const int EMPTY = -1;
const int DELETED = -2;
const int TABLE_SIZE = 11;

class OpenAddressTable {
private:
    int keys[TABLE_SIZE];
    int values[TABLE_SIZE];
    std::string method;
    int itemCount;
    int collisions;

    int primaryHash(int key) const {
        return key % TABLE_SIZE;
    }

    int secondaryHash(int key) const {
        int result = 7 - (key % 7);
        return result;
    }

public:
    OpenAddressTable(std::string probeMethod) {
        method = probeMethod;
        itemCount = 0;
        collisions = 0;
        for (int i = 0; i < TABLE_SIZE; i++) {
            keys[i] = EMPTY;
            values[i] = 0;
        }
    }

    void resetCollisions() {
        collisions = 0;
    }

    bool insert(int key, int value) {
        if (itemCount >= TABLE_SIZE) {
            std::cout << "Table is full, rehash needed." << std::endl;
            return false;
        }
        int home = primaryHash(key);
        for (int attempt = 0; attempt < TABLE_SIZE; attempt++) {
            int index = 0;
            if (method == "linear") {
                index = (home + attempt) % TABLE_SIZE;
            } else if (method == "quadratic") {
                index = (home + attempt * attempt) % TABLE_SIZE;
            } else {
                index = (home + attempt * secondaryHash(key)) % TABLE_SIZE;
            }
            if (keys[index] == EMPTY || keys[index] == DELETED) {
                keys[index] = key;
                values[index] = value;
                itemCount++;
                if (attempt > 0) {
                    collisions++;
                    std::cout << "  key " << key << " collided, probe "
                              << attempt << " -> slot " << index << std::endl;
                }
                return true;
            }
            if (keys[index] == key) {
                values[index] = value;
                return true;
            }
        }
        std::cout << "  key " << key << " could not be placed" << std::endl;
        return false;
    }

    int search(int key, int& probes) const {
        probes = 0;
        int home = primaryHash(key);
        for (int attempt = 0; attempt < TABLE_SIZE; attempt++) {
            int index = 0;
            if (method == "linear") {
                index = (home + attempt) % TABLE_SIZE;
            } else if (method == "quadratic") {
                index = (home + attempt * attempt) % TABLE_SIZE;
            } else {
                index = (home + attempt * secondaryHash(key)) % TABLE_SIZE;
            }
            probes++;
            if (keys[index] == EMPTY) {
                return -1;
            }
            if (keys[index] == key) {
                return values[index];
            }
        }
        return -1;
    }

    bool remove(int key) {
        int home = primaryHash(key);
        for (int attempt = 0; attempt < TABLE_SIZE; attempt++) {
            int index = 0;
            if (method == "linear") {
                index = (home + attempt) % TABLE_SIZE;
            } else if (method == "quadratic") {
                index = (home + attempt * attempt) % TABLE_SIZE;
            } else {
                index = (home + attempt * secondaryHash(key)) % TABLE_SIZE;
            }
            if (keys[index] == EMPTY) {
                return false;
            }
            if (keys[index] == key) {
                keys[index] = DELETED;
                itemCount--;
                return true;
            }
        }
        return false;
    }

    int getCollisions() const {
        return collisions;
    }

    double loadFactor() const {
        return (double)itemCount / (double)TABLE_SIZE;
    }

    void display() const {
        std::cout << "Table (" << method << " probing, size " << TABLE_SIZE << "):"
                  << std::endl;
        for (int i = 0; i < TABLE_SIZE; i++) {
            std::cout << "  [" << i << "] ";
            if (keys[i] == EMPTY) {
                std::cout << "empty";
            } else if (keys[i] == DELETED) {
                std::cout << "deleted";
            } else {
                std::cout << "key " << keys[i] << " value " << values[i];
            }
            std::cout << std::endl;
        }
    }
};

int main() {
    int testKeys[7] = {22, 33, 44, 11, 55, 66, 77};

    std::cout << "Linear probing:" << std::endl;
    OpenAddressTable linear("linear");
    for (int i = 0; i < 7; i++) {
        linear.insert(testKeys[i], testKeys[i] * 10);
    }
    linear.display();
    std::cout << "Collisions: " << linear.getCollisions()
              << "  Load factor: " << linear.loadFactor() << std::endl;

    std::cout << std::endl << "Quadratic probing:" << std::endl;
    OpenAddressTable quadratic("quadratic");
    for (int i = 0; i < 7; i++) {
        quadratic.insert(testKeys[i], testKeys[i] * 10);
    }
    quadratic.display();
    std::cout << "Collisions: " << quadratic.getCollisions() << std::endl;

    std::cout << std::endl << "Double hashing:" << std::endl;
    OpenAddressTable doubleHash("double");
    for (int i = 0; i < 7; i++) {
        doubleHash.insert(testKeys[i], testKeys[i] * 10);
    }
    doubleHash.display();
    std::cout << "Collisions: " << doubleHash.getCollisions() << std::endl;

    std::cout << std::endl;
    int probes = 0;
    int found = quadratic.search(44, probes);
    std::cout << "Search 44 : " << (found == -1 ? "not found" : "found")
              << "  probes " << probes << std::endl;
    found = quadratic.search(45, probes);
    std::cout << "Search 45 : " << (found == -1 ? "not found" : "found")
              << "  probes " << probes << std::endl;

    std::cout << "Delete 33 : " << (quadratic.remove(33) ? "done" : "missing") << std::endl;
    quadratic.display();

    system("pause");
    return 0;
}
