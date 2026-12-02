// TEMPLATE: hash table with open addressing / linear probing
// Keywords: linear probing, open addressing, closed hashing, probe, delete with tombstone
// No scenario: complete class plus main() exercising every operation.
#include <iostream>
using namespace std;

const int TABLE_SIZE = 11;
const int EMPTY = -1;
const int DELETED = -2;

class ProbingTable {
private:
    int keys[TABLE_SIZE];
    int values[TABLE_SIZE];
    int count;

    int hashFunction(int key) const {
        int index = key % TABLE_SIZE;
        return index < 0 ? index + TABLE_SIZE : index;
    }

public:
    ProbingTable() {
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
        for (int step = 0; step < TABLE_SIZE; step++) {
            int slot = (index + step) % TABLE_SIZE;
            if (keys[slot] == key) { values[slot] = value; return true; }   // update
            if (keys[slot] == DELETED && firstFree == -1) firstFree = slot;
            if (keys[slot] == EMPTY) {
                int target = (firstFree != -1) ? firstFree : slot;
                keys[target] = key;
                values[target] = value;
                count++;
                return true;
            }
        }
        if (firstFree != -1) {                   // only tombstones were free
            keys[firstFree] = key;
            values[firstFree] = value;
            count++;
            return true;
        }
        return false;
    }

    bool search(int key, int& found) const {
        int index = hashFunction(key);
        for (int step = 0; step < TABLE_SIZE; step++) {
            int slot = (index + step) % TABLE_SIZE;
            if (keys[slot] == EMPTY) return false;          // stop: never wrapped
            if (keys[slot] == key) { found = values[slot]; return true; }
        }
        return false;
    }

    bool remove(int key) {
        int index = hashFunction(key);
        for (int step = 0; step < TABLE_SIZE; step++) {
            int slot = (index + step) % TABLE_SIZE;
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
    ProbingTable table;

    table.insert(10, 100);
    table.insert(21, 210);           // 21 % 11 = 10 -> probe to 0
    table.insert(32, 320);           // 32 % 11 = 10 -> probe to 1
    table.insert(43, 430);
    table.insert(21, 999);           // update in place
    table.display();
    cout << "size          : " << table.size() << endl;

    int found = 0;
    if (table.search(32, found)) cout << "search 32     : " << found << endl;
    else cout << "search 32     : not found" << endl;

    cout << "remove 21     : " << (table.remove(21) ? "yes" : "no") << endl;
    if (table.search(32, found)) cout << "search 32 after: " << found << endl;
    else cout << "search 32 after: not found (tombstone broke the probe)" << endl;
    table.display();
    system("pause");
    return 0;
}
