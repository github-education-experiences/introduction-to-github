// KEYWORDS: hash table linear probing isbn library collision slot cluster
// Library ISBN lookup with linear probing
// Scenario: Library ISBN lookup with linear probing. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int TABLE_SIZE = 11;
const int EMPTY = -1;
const int DELETED = -2;

class HashTable {
private:
    int table[TABLE_SIZE];
    int count;
    int collisions;

    int hashOf(int key) {
        int index = key % TABLE_SIZE;
        if (index < 0) {
            index = index + TABLE_SIZE;
        }
        return index;
    }

public:
    HashTable() {
        // EMPTY marks a free slot, DELETED marks a slot freed by delete so the
        // search can keep probing past it.
        for (int i = 0; i < TABLE_SIZE; i++) {
            table[i] = EMPTY;
        }
        count = 0;
        collisions = 0;
    }

    bool isFull() {
        return count == TABLE_SIZE;
    }

    void insert(int key) {
        if (isFull()) {
            cout << "Hash table overflow: no free slot for " << key << endl;
            return;
        }
        int index = hashOf(key);
        int start = index;
        while (table[index] != EMPTY && table[index] != DELETED) {
            if (table[index] == key) {
                cout << "Duplicate key not inserted: " << key << endl;
                return;
            }
            collisions++;
            index = (index + 1) % TABLE_SIZE;
            if (index == start) {
                cout << "Hash table overflow while inserting " << key << endl;
                return;
            }
        }
        table[index] = key;
        count++;
    }

    bool search(int key) {
        int index = hashOf(key);
        int probes = 0;
        while (table[index] != EMPTY && probes < TABLE_SIZE) {
            if (table[index] == key) {
                return true;
            }
            index = (index + 1) % TABLE_SIZE;
            probes++;
        }
        return false;
    }

    void remove(int key) {
        int index = hashOf(key);
        int probes = 0;
        while (table[index] != EMPTY && probes < TABLE_SIZE) {
            if (table[index] == key) {
                table[index] = DELETED;
                count--;
                return;
            }
            index = (index + 1) % TABLE_SIZE;
            probes++;
        }
        cout << "Key not found in the table: " << key << endl;
    }

    double loadFactor() {
        return (double)count / TABLE_SIZE;
    }

    void display() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            cout << "Slot " << i << ": ";
            if (table[i] == EMPTY) {
                cout << "empty";
            } else if (table[i] == DELETED) {
                cout << "deleted";
            } else {
                cout << table[i];
            }
            cout << endl;
        }
        cout << "Items: " << count << "  Collisions: " << collisions
             << "  Load factor: " << loadFactor() << endl;
    }
};

int main() {
    HashTable table;

    table.insert(101);
    table.insert(205);
    table.insert(309);
    table.insert(413);
    // These two keys hash to the same slot, so probing is visible.
    table.insert(101 + TABLE_SIZE);
    table.insert(205 + TABLE_SIZE);
    table.display();

    cout << "Search " << 413 << ": " << (table.search(413) ? "found" : "not found") << endl;
    table.remove(413);
    cout << "Search after delete: " << (table.search(413) ? "found" : "not found") << endl;
    table.remove(777);
    table.display();

    system("pause");
    return 0;
}
