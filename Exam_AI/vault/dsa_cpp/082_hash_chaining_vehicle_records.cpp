// KEYWORDS: hash table chaining vehicle record collision bucket search
// Vehicle record lookup
// Scenario: Vehicle record lookup. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int TABLE_SIZE = 11;

class VehicleHashNode {
public:
    int key;
    VehicleHashNode* next;

    VehicleHashNode(int value) {
        key = value;
        next = NULL;
    }
};

class VehicleHash {
private:
    VehicleHashNode* table[TABLE_SIZE];
    int count;

    int hashOf(int key) {
        // Division method: key modulo table size gives the bucket index.
        int index = key % TABLE_SIZE;
        if (index < 0) {
            index = index + TABLE_SIZE;
        }
        return index;
    }

public:
    VehicleHash() {
        // Every bucket starts empty; collisions become a short chain.
        for (int i = 0; i < TABLE_SIZE; i++) {
            table[i] = NULL;
        }
        count = 0;
    }

    ~VehicleHash() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            VehicleHashNode* walk = table[i];
            while (walk != NULL) {
                VehicleHashNode* old = walk;
                walk = walk->next;
                delete old;
            }
            table[i] = NULL;
        }
    }

    void insert(int key) {
        int index = hashOf(key);
        VehicleHashNode* walk = table[index];
        while (walk != NULL) {
            if (walk->key == key) {
                cout << "Duplicate key not inserted: " << key << endl;
                return;
            }
            walk = walk->next;
        }
        VehicleHashNode* fresh = new VehicleHashNode(key);
        fresh->next = table[index];
        table[index] = fresh;
        count++;
    }

    bool search(int key) {
        int index = hashOf(key);
        VehicleHashNode* walk = table[index];
        while (walk != NULL) {
            if (walk->key == key) {
                return true;
            }
            walk = walk->next;
        }
        return false;
    }

    void remove(int key) {
        int index = hashOf(key);
        VehicleHashNode* walk = table[index];
        VehicleHashNode* previous = NULL;
        while (walk != NULL && walk->key != key) {
            previous = walk;
            walk = walk->next;
        }
        if (walk == NULL) {
            cout << "Key not found in the table: " << key << endl;
            return;
        }
        if (previous == NULL) {
            table[index] = walk->next;
        } else {
            previous->next = walk->next;
        }
        delete walk;
        count--;
    }

    double loadFactor() {
        return (double)count / TABLE_SIZE;
    }

    void display() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            cout << "Bucket " << i << ": ";
            VehicleHashNode* walk = table[i];
            if (walk == NULL) {
                cout << "empty";
            }
            while (walk != NULL) {
                cout << walk->key << " -> ";
                walk = walk->next;
            }
            cout << endl;
        }
        cout << "Items: " << count << "  Load factor: " << loadFactor() << endl;
    }
};

int main() {
    VehicleHash table;

    table.insert(101);
    table.insert(205);
    table.insert(309);
    table.insert(413);
    table.insert(101 + TABLE_SIZE);
    table.display();

    cout << "Search " << 205 << ": " << (table.search(205) ? "found" : "not found") << endl;
    cout << "Search 777: " << (table.search(777) ? "found" : "not found") << endl;

    table.remove(309);
    table.remove(777);
    table.display();

    system("pause");
    return 0;
}
