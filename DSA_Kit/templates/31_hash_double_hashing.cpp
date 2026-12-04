// TEMPLATE: hash table with double hashing (open addressing)
// Keywords: double hashing, second hash function, open addressing, collision, step size
// No scenario: complete class plus main() exercising every operation.
#include <iostream>
using namespace std;

const int TABLE_SIZE = 13;
const int SECOND_PRIME = 7;
const int EMPTY = -1;
const int DELETED = -2;

class DoubleHashTable {
private:
    int keys[TABLE_SIZE];
    int values[TABLE_SIZE];
    int count;

    int hashOne(int key) const {
        int index = key % TABLE_SIZE;
        return index < 0 ? index + TABLE_SIZE : index;
    }

    // step must never be zero, so it cannot divide the table evenly
    int hashTwo(int key) const {
        int step = SECOND_PRIME - (key % SECOND_PRIME);
        return step <= 0 ? 1 : step;
    }

    int probeSlot(int index, int key, int attempt) const {
        return (index + attempt * hashTwo(key)) % TABLE_SIZE;
    }

public:
    DoubleHashTable() {
        for (int i = 0; i < TABLE_SIZE; i++) { keys[i] = EMPTY; values[i] = 0; }
        count = 0;
    }

    bool isEmpty() const { return count == 0; }
    bool isFull()  const { return count == TABLE_SIZE; }
    int  size()    const { return count; }

    bool insert(int key, int value) {
        if (isFull()) { cout << "Table is full" << endl; return false; }
        int index = hashOne(key);
        int firstFree = -1;
        int firstTomb = -1;
        for (int attempt = 0; attempt < TABLE_SIZE; attempt++) {
            int slot = probeSlot(index, key, attempt);
            if (keys[slot] == key) { values[slot] = value; return true; }  // update
            if (keys[slot] == DELETED && firstTomb == -1) firstTomb = slot;
            if (keys[slot] == EMPTY && firstFree == -1) firstFree = slot;
        }
        if (firstFree == -1 && firstTomb != -1) firstFree = firstTomb;
        if (firstFree == -1) { cout << "No free slot found" << endl; return false; }
        keys[firstFree] = key;
        values[firstFree] = value;
        count++;
        return true;
    }

    bool search(int key, int& found) const {
        int index = hashOne(key);
        for (int attempt = 0; attempt < TABLE_SIZE; attempt++) {
            int slot = probeSlot(index, key, attempt);
            if (keys[slot] == EMPTY) return false;
            if (keys[slot] == key) { found = values[slot]; return true; }
        }
        return false;
    }

    bool remove(int key) {
        int index = hashOne(key);
        for (int attempt = 0; attempt < TABLE_SIZE; attempt++) {
            int slot = probeSlot(index, key, attempt);
            if (keys[slot] == EMPTY) return false;
            if (keys[slot] == key) { keys[slot] = DELETED; count--; return true; }
        }
        return false;
    }

    void display() const {
        for (int i = 0; i < TABLE_SIZE; i++) {
            cout << "slot " << i << ": ";
            if (keys[i] == EMPTY) cout << "(empty)";
            else if (keys[i] == DELETED) cout << "(deleted)";
            else cout << "(" << keys[i] << "," << values[i] << ")";
            cout << endl;
        }
    }
};

int main() {
    DoubleHashTable table;

    table.insert(10, 100);        // 10 % 13 = 10, step = 7 - 3 = 4
    table.insert(23, 230);        // 23 % 13 = 10, collides with 10
    table.insert(36, 360);        // 36 % 13 = 10, collides again
    table.insert(49, 490);
    table.insert(23, 999);        // update in place
    table.display();
    cout << "size           : " << table.size() << endl;
    cout << "empty          : " << (table.isEmpty() ? "yes" : "no") << endl;

    int found = 0;
    if (table.search(36, found)) cout << "search 36      : " << found << endl;
    else cout << "search 36      : not found" << endl;

    cout << "remove 23      : " << (table.remove(23) ? "yes" : "no") << endl;
    if (table.search(36, found)) cout << "search 36 after: " << found << endl;
    else cout << "search 36 after: not found (probe chain broken)" << endl;

    if (table.search(99, found)) cout << "search 99      : " << found << endl;
    else cout << "search 99      : not found" << endl;

    table.display();
    system("pause");
    return 0;
}
