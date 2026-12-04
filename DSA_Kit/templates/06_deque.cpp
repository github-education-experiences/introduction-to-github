// TEMPLATE: double ended queue (insert and delete at both ends)
// Keywords: deque, double ended queue, insertFront, insertRear, deleteFront, deleteRear
// No scenario: complete class plus main() exercising every operation.
#include <iostream>
using namespace std;

struct Node {
    int data;
    Node* prev;
    Node* next;
    Node(int value) : data(value), prev(NULL), next(NULL) {}
};

class Deque {
private:
    Node* head;          // front end
    Node* tail;          // rear end
    int count;

public:
    Deque() { head = tail = NULL; count = 0; }
    ~Deque() { while (!isEmpty()) deleteFront(); }

    bool isEmpty() const { return head == NULL; }
    int  size()    const { return count; }

    void insertFront(int value) {
        Node* node = new Node(value);
        node->next = head;
        if (head != NULL) head->prev = node;
        head = node;
        if (tail == NULL) tail = node;
        count++;
    }

    void insertRear(int value) {
        Node* node = new Node(value);
        node->prev = tail;
        if (tail != NULL) tail->next = node;
        tail = node;
        if (head == NULL) head = node;
        count++;
    }

    int deleteFront() {
        if (isEmpty()) { cout << "Deque is empty" << endl; return -1; }
        Node* old = head;
        int value = old->data;
        head = head->next;
        if (head == NULL) tail = NULL; else head->prev = NULL;
        delete old;
        count--;
        return value;
    }

    int deleteRear() {
        if (isEmpty()) { cout << "Deque is empty" << endl; return -1; }
        Node* old = tail;
        int value = old->data;
        tail = tail->prev;
        if (tail == NULL) head = NULL; else tail->next = NULL;
        delete old;
        count--;
        return value;
    }

    bool contains(int value) const {
        for (Node* walk = head; walk != NULL; walk = walk->next)
            if (walk->data == value) return true;
        return false;
    }

    int front() const { return isEmpty() ? -1 : head->data; }
    int rear()  const { return isEmpty() ? -1 : tail->data; }

    void display() const {
        cout << "front -> ";
        for (Node* walk = head; walk != NULL; walk = walk->next) cout << walk->data << " ";
        cout << "<- rear" << endl;
    }
};

int main() {
    Deque deque;

    deque.insertRear(20);
    deque.insertRear(30);
    deque.insertFront(10);
    deque.insertFront(5);
    cout << "after inserts : "; deque.display();
    cout << "front / rear  : " << deque.front() << " / " << deque.rear() << endl;

    cout << "deleteFront   : " << deque.deleteFront() << endl;
    cout << "deleteRear    : " << deque.deleteRear() << endl;
    cout << "after deletes : "; deque.display();
    cout << "size          : " << deque.size() << endl;

    cout << (deque.contains(30) ? "30 found in deque" : "30 not found in deque") << endl;
    while (!deque.isEmpty()) deque.deleteFront();
    deque.deleteRear();              // empty message
    system("pause");
    return 0;
}
