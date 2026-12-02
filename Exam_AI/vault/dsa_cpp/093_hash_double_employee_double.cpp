// KEYWORDS: double hashing employee record probe collision table
// Employee record with double hashing
// Scenario: Employee record with double hashing. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int TABLE_SIZE = 13;
const int EMPTY = -1;
const int DELETED = -2;

class EmployeeHash {
private:
    int table[TABLE_SIZE];
    int count;

    int hashOne(int key) {
        return key % TABLE_SIZE;
    }

    int hashTwo(int key) {
        // The second hash must never return 0, or the probe would not move.
        int step = 1 + (key % (TABLE_SIZE - 1));
        return step;
    }

public:
    EmployeeHash() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            table[i] = EMPTY;
        }
        count = 0;
    }

    bool isFull() {
        return count == TABLE_SIZE;
    }

    void insert(int key) {
        if (isFull()) {
            cout << "Hash table overflow: no free slot for " << key << endl;
            return;
        }
        int home = hashOne(key);
        int step = hashTwo(key);
        for (int attempt = 0; attempt < TABLE_SIZE; attempt++) {
            int index = (home + attempt * step) % TABLE_SIZE;
            if (table[index] == key) {
                cout << "Duplicate key not inserted: " << key << endl;
                return;
            }
            if (table[index] == EMPTY || table[index] == DELETED) {
                table[index] = key;
                count++;
                return;
            }
        }
        cout << "Hash table overflow: no slot found for " << key << endl;
    }

    bool search(int key) {
        int home = hashOne(key);
        int step = hashTwo(key);
        for (int attempt = 0; attempt < TABLE_SIZE; attempt++) {
            int index = (home + attempt * step) % TABLE_SIZE;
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
        int home = hashOne(key);
        int step = hashTwo(key);
        for (int attempt = 0; attempt < TABLE_SIZE; attempt++) {
            int index = (home + attempt * step) % TABLE_SIZE;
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
        cout << "Items: " << count << "  Load factor: " << loadFactor() << endl;
    }
};

int main() {
    EmployeeHash table;

    table.insert(161);
    table.insert(272);
    table.insert(383);
    table.insert(494);
    table.insert(161 + TABLE_SIZE);
    table.display();

    cout << "Search " << 272 << ": " << (table.search(272) ? "found" : "not found") << endl;
    table.remove(272);
    cout << "Search after delete: " << (table.search(272) ? "found" : "not found") << endl;
    table.remove(777);
    table.display();

    system("pause");
    return 0;
}
