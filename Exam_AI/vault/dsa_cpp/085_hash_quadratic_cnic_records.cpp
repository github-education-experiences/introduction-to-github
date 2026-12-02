// KEYWORDS: hash table quadratic probing cnic record collision slot
// CNIC records with quadratic probing
// Scenario: CNIC records with quadratic probing. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int TABLE_SIZE = 11;
const int EMPTY = -1;
const int DELETED = -2;

class CnicHash {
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
    CnicHash() {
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
        int home = hashOf(key);
        for (int step = 0; step < TABLE_SIZE; step++) {
            // Quadratic probing: home + 1, +4, +9 ... wraps around the table.
            int index = (home + step * step) % TABLE_SIZE;
            if (table[index] == key) {
                cout << "Duplicate key not inserted: " << key << endl;
                return;
            }
            if (table[index] == EMPTY || table[index] == DELETED) {
                table[index] = key;
                count++;
                if (step > 0) {
                    collisions++;
                }
                return;
            }
        }
        cout << "Hash table overflow while inserting " << key << endl;
    }

    bool search(int key) {
        int home = hashOf(key);
        for (int step = 0; step < TABLE_SIZE; step++) {
            int index = (home + step * step) % TABLE_SIZE;
            if (table[index] == key) {
                return true;
            }
            if (table[index] == EMPTY) {
                return false;
            }
        }
        return false;
    }

    void remove(int key) {
        int home = hashOf(key);
        for (int step = 0; step < TABLE_SIZE; step++) {
            int index = (home + step * step) % TABLE_SIZE;
            if (table[index] == key) {
                table[index] = DELETED;
                count--;
                return;
            }
            if (table[index] == EMPTY) {
                break;
            }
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
    CnicHash table;

    table.insert(121);
    table.insert(232);
    table.insert(343);
    table.insert(454);
    table.insert(121 + TABLE_SIZE);
    table.insert(121 + 2 * TABLE_SIZE);
    table.display();

    cout << "Search " << 343 << ": " << (table.search(343) ? "found" : "not found") << endl;
    table.remove(343);
    cout << "Search after delete: " << (table.search(343) ? "found" : "not found") << endl;
    table.remove(777);
    table.display();

    system("pause");
    return 0;
}
