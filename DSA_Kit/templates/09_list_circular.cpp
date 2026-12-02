// TEMPLATE: circular singly linked list (last node points back to the first)
// Keywords: circular linked list, ring, josephus, loop list, last node to first
// No scenario: complete class plus main() exercising every operation.
#include <iostream>
using namespace std;

struct Node {
    int data;
    Node* next;
    Node(int value) : data(value), next(NULL) {}
};

class CircularList {
private:
    Node* last;          // last->next is the head, so one pointer is enough
    int count;

public:
    CircularList() { last = NULL; count = 0; }
    ~CircularList() { clear(); }

    bool isEmpty() const { return last == NULL; }
    int  size()    const { return count; }

    void insertEnd(int value) {
        Node* node = new Node(value);
        if (last == NULL) { last = node; node->next = node; }
        else { node->next = last->next; last->next = node; last = node; }
        count++;
    }

    void insertStart(int value) {
        insertEnd(value);            // insert at the end, move the ring back one
        last = last->next;           // the old first node is now the last
    }

    int deleteStart() {
        if (last == NULL) { cout << "List is empty" << endl; return -1; }
        Node* head = last->next;
        int value = head->data;
        if (head == last) last = NULL;
        else last->next = head->next;
        delete head;
        count--;
        return value;
    }

    int search(int value) const {
        if (last == NULL) return -1;
        Node* walk = last->next;
        for (int index = 0; index < count; index++) {
            if (walk->data == value) return index;
            walk = walk->next;
        }
        return -1;
    }

    void display() const {
        if (last == NULL) { cout << "(empty)" << endl; return; }
        Node* walk = last->next;
        cout << "head -> ";
        for (int index = 0; index < count; index++) { cout << walk->data << " -> "; walk = walk->next; }
        cout << "(back to head)" << endl;
    }

    // Josephus style elimination: every step-th node is removed until one is left
    int eliminateEvery(int step) {
        if (last == NULL) return -1;
        Node* previous = last;
        Node* current = last->next;
        while (current->next != current) {
            for (int i = 1; i < step; i++) { previous = current; current = current->next; }
            previous->next = current->next;
            cout << "removed " << current->data << endl;
            delete current;
            current = previous->next;
            count--;
        }
        last = current;
        return current->data;
    }

    void clear() {
        while (last != NULL) deleteStart();
    }
};

int main() {
    CircularList list;

    list.insertEnd(10);
    list.insertEnd(20);
    list.insertEnd(30);
    list.insertStart(5);
    list.display();
    cout << "size         : " << list.size() << endl;
    cout << "search 20    : index " << list.search(20) << endl;

    cout << (list.search(99) == -1 ? "99 not found in ring" : "99 found") << endl;
    cout << "deleteStart  : " << list.deleteStart() << endl;
    list.display();

    while (!list.isEmpty()) list.deleteStart();
    list.deleteStart();              // empty message

    CircularList players;
    for (int i = 1; i <= 7; i++) players.insertEnd(i);
    players.display();
    cout << "survivor     : " << players.eliminateEvery(3) << endl;
    system("pause");
    return 0;
}
