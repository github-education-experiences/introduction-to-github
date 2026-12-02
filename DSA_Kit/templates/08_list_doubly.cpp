// TEMPLATE: doubly linked list (two way links, both direction traversals)
// Keywords: doubly linked list, double linked list, prev pointer, backward traversal
// No scenario: complete class plus main() exercising every operation.
#include <iostream>
using namespace std;

struct Node {
    int data;
    Node* prev;
    Node* next;
    Node(int value) : data(value), prev(NULL), next(NULL) {}
};

class DoublyList {
private:
    Node* head;
    Node* tail;
    int count;

public:
    DoublyList() { head = tail = NULL; count = 0; }
    ~DoublyList() { clear(); }

    bool isEmpty() const { return head == NULL; }
    int  size()    const { return count; }

    void insertStart(int value) {
        Node* node = new Node(value);
        node->next = head;
        if (head != NULL) head->prev = node;
        head = node;
        if (tail == NULL) tail = node;
        count++;
    }

    void insertEnd(int value) {
        Node* node = new Node(value);
        node->prev = tail;
        if (tail != NULL) tail->next = node;
        tail = node;
        if (head == NULL) head = node;
        count++;
    }

    void insertAt(int index, int value) {
        if (index <= 0) { insertStart(value); return; }
        if (index >= count) { insertEnd(value); return; }
        Node* walk = head;
        for (int i = 0; i < index; i++) walk = walk->next;
        Node* node = new Node(value);
        node->next = walk;
        node->prev = walk->prev;
        walk->prev->next = node;
        walk->prev = node;
        count++;
    }

    int deleteAt(int index) {
        if (index < 0 || index >= count) { cout << "Bad delete" << endl; return -1; }
        Node* walk = head;
        for (int i = 0; i < index; i++) walk = walk->next;
        int value = walk->data;
        if (walk->prev != NULL) walk->prev->next = walk->next; else head = walk->next;
        if (walk->next != NULL) walk->next->prev = walk->prev; else tail = walk->prev;
        delete walk;
        count--;
        return value;
    }

    int search(int value) const {
        int index = 0;
        for (Node* walk = head; walk != NULL; walk = walk->next, index++)
            if (walk->data == value) return index;
        return -1;
    }

    void displayForward() const {
        cout << "forward  : ";
        for (Node* walk = head; walk != NULL; walk = walk->next) cout << walk->data << " ";
        cout << endl;
    }

    void displayBackward() const {
        cout << "backward : ";
        for (Node* walk = tail; walk != NULL; walk = walk->prev) cout << walk->data << " ";
        cout << endl;
    }

    void clear() {
        Node* walk = head;
        while (walk != NULL) { Node* next = walk->next; delete walk; walk = next; }
        head = tail = NULL;
        count = 0;
    }
};

int main() {
    DoublyList list;

    list.insertEnd(20);
    list.insertEnd(30);
    list.insertStart(10);
    list.insertAt(3, 40);
    list.insertAt(2, 25);
    list.displayForward();
    list.displayBackward();
    cout << "size          : " << list.size() << endl;

    cout << "search 25     : index " << list.search(25) << endl;
    cout << (list.search(99) == -1 ? "99 not found in list" : "99 found") << endl;
    cout << "delete index 0: " << list.deleteAt(0) << endl;
    cout << "delete index 3: " << list.deleteAt(3) << endl;
    list.displayForward();
    list.displayBackward();

    while (!list.isEmpty()) list.deleteAt(0);
    list.deleteAt(0);                // empty message
    system("pause");
    return 0;
}
