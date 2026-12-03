// TEMPLATE: hash table with quadratic probing (open addressing)
// Keywords: quadratic probing, open addressing, closed hashing, collision, probe sequence
// No scenario: complete class plus main() exercising every operation.
#include <iostream>
using namespace std;

const int TABLE_SIZE = 11;
const int EMPTY = -1;
const int DELETED = -2;

class QuadraticTable {
private:
    int keys[TABLE_SIZE];
    int values[TABLE_SIZE];
    int count;

    int hashFunction(int key) const {
        int index = key % TABLE_SIZE;
        return index < 0 ? index + TABLE_SIZE : index;
    }

    // quadratic probe: hash + 1^2, hash + 2^2, hash + 3^2 ...
    int probeSlot(int index, int step) const {
        return (index + step * step) % TABLE_SIZE;
    }

public:
    QuadraticTable() {
        for (int i = 0; i < TABLE_SIZE; i++) { keys[i] = EMPTY; values[i] = 0; }
        count = 0;
    }

    bool isEmpty() const { return count == 0; }
    bool isFull()  const { return count == TABLE_SIZE; }
    int  size()    const { return count; }

    bool insert(int key, int value) {
        if (isFull()) { cout << "Table is full" << endl; return false; }
        int index = hashFunction(key);
        int firstFree = -1;
        int firstTomb = -1;
        for (int step = 0; step < TABLE_SIZE; step++) {
            int slot = probeSlot(index, step);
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
        int index = hashFunction(key);
        for (int step = 0; step < TABLE_SIZE; step++) {
            int slot = probeSlot(index, step);
            if (keys[slot] == EMPTY) return false;
            if (keys[slot] == key) { found = values[slot]; return true; }
        }
        return false;
    }

    bool remove(int key) {
        int index = hashFunction(key);
        for (int step = 0; step < TABLE_SIZE; step++) {
            int slot = probeSlot(index, step);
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
    QuadraticTable table;

    table.insert(10, 100);
    table.insert(21, 210);        // 21 % 11 = 10, step 1 -> (10+1) % 11 = 0
    table.insert(32, 320);        // 32 % 11 = 10, step 2 -> (10+4) % 11 = 3
    table.insert(43, 430);        // 43 % 11 = 10, step 3 -> (10+9) % 11 = 8
    table.insert(21, 999);        // update in place
    table.display();
    cout << "size           : " << table.size() << endl;
    cout << "empty          : " << (table.isEmpty() ? "yes" : "no") << endl;

    int found = 0;
    if (table.search(32, found)) cout << "search 32      : " << found << endl;
    else cout << "search 32      : not found" << endl;

    cout << "remove 21      : " << (table.remove(21) ? "yes" : "no") << endl;
    if (table.search(32, found)) cout << "search 32 after: " << found << endl;
    else cout << "search 32 after: not found (probe chain broken)" << endl;

    if (table.search(99, found)) cout << "search 99      : " << found << endl;
    else cout << "search 99      : not found" << endl;

    table.display();
    system("pause");
    return 0;
}
