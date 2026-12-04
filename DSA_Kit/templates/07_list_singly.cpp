// TEMPLATE: singly linked list with every standard operation
// Keywords: linked list, singly linked list, insertAt, deleteAt, search, reverse, count
// No scenario: complete class plus main() exercising every operation.
#include <iostream>
using namespace std;

struct Node {
    int data;
    Node* next;
    Node(int value) : data(value), next(NULL) {}
};

class LinkedList {
private:
    Node* head;
    int count;
    int lengthOf(Node* node) const {
        int total = 0;
        while (node != NULL) { total++; node = node->next; }
        return total;
    }

public:
    LinkedList() { head = NULL; count = 0; }
    ~LinkedList() { clear(); }

    bool isEmpty() const { return head == NULL; }
    int  size() const { return count; }

    void insertStart(int value) {
        Node* node = new Node(value);
        node->next = head;
        head = node;
        count++;
    }

    void insertEnd(int value) {
        Node* node = new Node(value);
        if (head == NULL) { head = node; count++; return; }
        Node* walk = head;
        while (walk->next != NULL) walk = walk->next;
        walk->next = node;
        count++;
    }

    void insertAt(int index, int value) {
        if (index <= 0) { insertStart(value); return; }
        if (index >= count) { insertEnd(value); return; }
        Node* walk = head;
        for (int i = 0; i < index - 1; i++) walk = walk->next;
        Node* node = new Node(value);
        node->next = walk->next;
        walk->next = node;
        count++;
    }

    int deleteStart() {
        if (head == NULL) { cout << "List is empty" << endl; return -1; }
        Node* old = head;
        int value = old->data;
        head = head->next;
        delete old;
        count--;
        return value;
    }

    int deleteAt(int index) {
        if (head == NULL || index < 0 || index >= count) { cout << "Bad delete" << endl; return -1; }
        if (index == 0) return deleteStart();
        Node* walk = head;
        for (int i = 0; i < index - 1; i++) walk = walk->next;
        Node* old = walk->next;
        int value = old->data;
        walk->next = old->next;
        delete old;
        count--;
        return value;
    }

    int search(int value) const {
        int index = 0;
        for (Node* walk = head; walk != NULL; walk = walk->next, index++)
            if (walk->data == value) return index;
        return -1;
    }

    void reverse() {
        Node* previous = NULL;
        Node* current = head;
        while (current != NULL) {
            Node* next = current->next;
            current->next = previous;
            previous = current;
            current = next;
        }
        head = previous;
    }

    int maximum() const {
        if (head == NULL) return -1;
        int best = head->data;
        for (Node* walk = head; walk != NULL; walk = walk->next)
            if (walk->data > best) best = walk->data;
        return best;
    }

    void clear() {
        while (head != NULL) { Node* old = head; head = head->next; delete old; }
        count = 0;
    }

    void display() const {
        cout << "head -> ";
        for (Node* walk = head; walk != NULL; walk = walk->next) cout << walk->data << " -> ";
        cout << "NULL" << endl;
    }

    int recursiveLength() const { return lengthOf(head); }
};

int main() {
    LinkedList list;

    list.insertEnd(20);
    list.insertEnd(30);
    list.insertStart(10);
    list.insertAt(2, 25);
    list.insertAt(9, 40);            // past the end -> appended
    cout << "after inserts : "; list.display();
    cout << "size          : " << list.size() << " (recursive: " << list.recursiveLength() << ")" << endl;

    cout << "search 25     : index " << list.search(25) << endl;
    cout << "search 99     : index " << list.search(99) << endl;
    cout << "maximum       : " << list.maximum() << endl;

    cout << (list.search(99) == -1 ? "99 not found in list" : "99 found") << endl;
    cout << "delete index 1: " << list.deleteAt(1) << endl;
    cout << "after delete  : "; list.display();

    list.reverse();
    cout << "after reverse : "; list.display();

    while (!list.isEmpty()) cout << "drained       : " << list.deleteStart() << endl;
    list.deleteStart();              // empty message
    system("pause");
    return 0;
}
