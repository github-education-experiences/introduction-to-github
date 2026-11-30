// KEYWORDS: hash table chaining collision resolution separate chaining load factor search insert delete dictionary
#include <iostream>
#include <string>

struct HashNode {
    int key;
    std::string value;
    HashNode* next;

    HashNode(int k, std::string v) {
        key = k;
        value = v;
        next = NULL;
    }
};

class ChainedHashTable {
private:
    HashNode* buckets[13];
    int tableSize;
    int itemCount;

    int hashFunction(int key) const {
        int index = key % tableSize;
        if (index < 0) {
            index = index + tableSize;
        }
        return index;
    }

public:
    ChainedHashTable(int size) {
        tableSize = (size > 0 && size <= 13) ? size : 13;
        itemCount = 0;
        for (int i = 0; i < 13; i++) {
            buckets[i] = NULL;
        }
    }

    ~ChainedHashTable() {
        for (int i = 0; i < tableSize; i++) {
            HashNode* current = buckets[i];
            while (current != NULL) {
                HashNode* next = current->next;
                delete current;
                current = next;
            }
        }
    }

    void insert(int key, std::string value) {
        int index = hashFunction(key);
        HashNode* current = buckets[index];
        while (current != NULL) {
            if (current->key == key) {
                current->value = value;
                return;
            }
            current = current->next;
        }
        HashNode* node = new HashNode(key, value);
        node->next = buckets[index];
        buckets[index] = node;
        itemCount++;
    }

    std::string search(int key) const {
        int index = hashFunction(key);
        HashNode* current = buckets[index];
        while (current != NULL) {
            if (current->key == key) {
                return current->value;
            }
            current = current->next;
        }
        return "";
    }

    bool remove(int key) {
        int index = hashFunction(key);
        HashNode* current = buckets[index];
        HashNode* previous = NULL;
        while (current != NULL) {
            if (current->key == key) {
                if (previous == NULL) {
                    buckets[index] = current->next;
                } else {
                    previous->next = current->next;
                }
                delete current;
                itemCount--;
                return true;
            }
            previous = current;
            current = current->next;
        }
        return false;
    }

    double loadFactor() const {
        return (double)itemCount / (double)tableSize;
    }

    void display() const {
        std::cout << "Hash table with separate chaining:" << std::endl;
        for (int i = 0; i < tableSize; i++) {
            std::cout << "  [" << i << "]";
            HashNode* current = buckets[i];
            if (current == NULL) {
                std::cout << " empty";
            }
            while (current != NULL) {
                std::cout << " -> (" << current->key << ", "
                          << current->value << ")";
                current = current->next;
            }
            std::cout << std::endl;
        }
        std::cout << "Items: " << itemCount
                  << "  Load factor: " << loadFactor() << std::endl;
    }

    int longestChain() const {
        int longest = 0;
        for (int i = 0; i < tableSize; i++) {
            int length = 0;
            HashNode* current = buckets[i];
            while (current != NULL) {
                length++;
                current = current->next;
            }
            if (length > longest) {
                longest = length;
            }
        }
        return longest;
    }
};

int main() {
    ChainedHashTable table(7);
    table.insert(15, "apple");
    table.insert(11, "banana");
    table.insert(27, "cherry");
    table.insert(8, "date");
    table.insert(12, "fig");
    table.insert(4, "grape");

    table.display();

    std::cout << std::endl;
    std::cout << "Search 27 : " << table.search(27) << std::endl;
    std::cout << "Search 99 : "
              << (table.search(99) == "" ? "not found" : table.search(99)) << std::endl;
    std::cout << "Longest chain: " << table.longestChain() << std::endl;

    std::cout << "Delete 11 : " << (table.remove(11) ? "done" : "missing") << std::endl;
    std::cout << "Delete 11 : " << (table.remove(11) ? "done" : "missing") << std::endl;
    table.display();

    system("pause");
    return 0;
}
