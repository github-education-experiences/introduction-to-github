// TEMPLATE: hash table with separate chaining (array of linked lists)
// Keywords: hashing, hash table, chaining, collision, bucket, load factor, search, delete
// No scenario: complete class plus main() exercising every operation.
#include <iostream>
using namespace std;

const int TABLE_SIZE = 7;

struct Node {
    int key;
    int value;
    Node* next;
    Node(int k, int v) : key(k), value(v), next(NULL) {}
};

class HashTable {
private:
    Node* table[TABLE_SIZE];
    int count;

    int hashFunction(int key) const {
        int index = key % TABLE_SIZE;
        return index < 0 ? index + TABLE_SIZE : index;
    }

public:
    HashTable() { for (int i = 0; i < TABLE_SIZE; i++) table[i] = NULL; count = 0; }
    ~HashTable() { clear(); }

    bool isEmpty() const { return count == 0; }
    int  size()    const { return count; }

    void insert(int key, int value) {
        int index = hashFunction(key);
        for (Node* walk = table[index]; walk != NULL; walk = walk->next) {
            if (walk->key == key) { walk->value = value; return; }   // update
        }
        Node* node = new Node(key, value);
        node->next = table[index];
        table[index] = node;
        count++;
    }

    bool search(int key, int& found) const {
        int index = hashFunction(key);
        for (Node* walk = table[index]; walk != NULL; walk = walk->next) {
            if (walk->key == key) { found = walk->value; return true; }
        }
        return false;
    }

    bool remove(int key) {
        int index = hashFunction(key);
        Node* previous = NULL;
        Node* walk = table[index];
        while (walk != NULL) {
            if (walk->key == key) {
                if (previous == NULL) table[index] = walk->next;
                else previous->next = walk->next;
                delete walk;
                count--;
                return true;
            }
            previous = walk;
            walk = walk->next;
        }
        return false;
    }

    double loadFactor() const { return (double)count / TABLE_SIZE; }

    void display() const {
        for (int i = 0; i < TABLE_SIZE; i++) {
            cout << "bucket " << i << ": ";
            if (table[i] == NULL) { cout << "(empty)" << endl; continue; }
            for (Node* walk = table[i]; walk != NULL; walk = walk->next)
                cout << "(" << walk->key << "," << walk->value << ") -> ";
            cout << "NULL" << endl;
        }
    }

    void clear() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            while (table[i] != NULL) { Node* old = table[i]; table[i] = old->next; delete old; }
        }
        count = 0;
    }
};

int main() {
    HashTable table;

    table.insert(10, 100);
    table.insert(20, 200);
    table.insert(17, 170);           // 17 % 7 = 3
    table.insert(24, 240);           // 24 % 7 = 3 -> collision, chained
    table.insert(31, 310);           // 31 % 7 = 3 -> chained again
    table.insert(20, 999);           // duplicate key -> value replaced
    table.display();
    cout << "size          : " << table.size() << endl;
    cout << "load factor   : " << table.loadFactor() << endl;

    int found = 0;
    if (table.search(24, found)) cout << "search 24     : " << found << endl;
    else cout << "search 24     : not found" << endl;
    if (table.search(99, found)) cout << "search 99     : " << found << endl;
    else cout << "search 99     : not found" << endl;

    cout << "remove 17     : " << (table.remove(17) ? "yes" : "no") << endl;
    cout << "remove 99     : " << (table.remove(99) ? "yes" : "no") << endl;
    table.display();
    system("pause");
    return 0;
}
