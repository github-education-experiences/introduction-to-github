// KEYWORDS: hash table hashing linear probing collision open addressing insert search delete display integer keys
#include <iostream>
#include <string>

const int TABLE_SIZE = 11;
const int EMPTY = 0;
const int USED = 1;
const int DELETED = 2;

class HashTable {
private:
    int keys[TABLE_SIZE];
    int states[TABLE_SIZE];
    int count;

    int hashFunction(int key) const {
        int index = key % TABLE_SIZE;
        if (index < 0) {
            index += TABLE_SIZE;
        }
        return index;
    }

public:
    HashTable() {
        count = 0;
        for (int i = 0; i < TABLE_SIZE; i++) {
            keys[i] = 0;
            states[i] = EMPTY;
        }
    }

    bool insertKey(int key) {
        if (count >= TABLE_SIZE) {
            std::cout << "Table is full, cannot insert " << key << std::endl;
            return false;
        }
        int index = hashFunction(key);
        for (int step = 0; step < TABLE_SIZE; step++) {
            int probe = (index + step) % TABLE_SIZE;
            if (states[probe] != USED) {
                keys[probe] = key;
                states[probe] = USED;
                count++;
                std::cout << "inserted " << key << " at index " << probe << std::endl;
                return true;
            }
        }
        return false;
    }

    bool searchKey(int key) const {
        int index = hashFunction(key);
        for (int step = 0; step < TABLE_SIZE; step++) {
            int probe = (index + step) % TABLE_SIZE;
            if (states[probe] == EMPTY) {
                return false;
            }
            if (states[probe] == USED && keys[probe] == key) {
                std::cout << key << " found at index " << probe << std::endl;
                return true;
            }
        }
        return false;
    }

    bool deleteKey(int key) {
        int index = hashFunction(key);
        for (int step = 0; step < TABLE_SIZE; step++) {
            int probe = (index + step) % TABLE_SIZE;
            if (states[probe] == EMPTY) {
                return false;
            }
            if (states[probe] == USED && keys[probe] == key) {
                states[probe] = DELETED;
                count--;
                std::cout << key << " deleted from index " << probe << std::endl;
                return true;
            }
        }
        return false;
    }

    void display() const {
        std::cout << "index : value" << std::endl;
        for (int i = 0; i < TABLE_SIZE; i++) {
            std::cout << "  " << i << "   : ";
            if (states[i] == USED) {
                std::cout << keys[i];
            } else if (states[i] == DELETED) {
                std::cout << "(deleted)";
            } else {
                std::cout << "(empty)";
            }
            std::cout << std::endl;
        }
    }
};

int main() {
    HashTable table;
    int values[8] = {22, 33, 44, 55, 66, 77, 88, 11};
    for (int i = 0; i < 8; i++) {
        table.insertKey(values[i]);
    }
    std::cout << std::endl;
    table.display();
    std::cout << std::endl;
    table.searchKey(44);
    table.searchKey(99);
    table.deleteKey(33);
    table.searchKey(44);
    std::cout << std::endl;
    table.display();

    system("pause");
    return 0;
}
