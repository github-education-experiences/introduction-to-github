// TEMPLATE: queue using a linked list (dynamic FIFO)
// Keywords: queue linked list, linked queue, enqueue dequeue nodes, dynamic queue
// No scenario: every node operation is written once and main() tests all of them.
#include <iostream>
using namespace std;

struct Node {
    int data;
    Node* next;
    Node(int value) : data(value), next(NULL) {}
};

class LinkedQueue {
private:
    Node* frontNode;
    Node* rearNode;
    int count;

public:
    LinkedQueue() { frontNode = NULL; rearNode = NULL; count = 0; }
    ~LinkedQueue() { while (!isEmpty()) dequeue(); }

    bool isEmpty() const { return frontNode == NULL; }
    int  size()    const { return count; }

    void enqueue(int value) {
        Node* node = new Node(value);
        if (rearNode == NULL) { frontNode = rearNode = node; }
        else { rearNode->next = node; rearNode = node; }
        count++;
    }

    int dequeue() {
        if (isEmpty()) { cout << "Queue is empty" << endl; return -1; }
        Node* old = frontNode;
        int value = old->data;
        frontNode = frontNode->next;
        if (frontNode == NULL) rearNode = NULL;   // last node removed
        delete old;
        count--;
        return value;
    }

    int front() const {
        if (isEmpty()) { cout << "Queue is empty" << endl; return -1; }
        return frontNode->data;
    }

    int rear() const {
        if (isEmpty()) { cout << "Queue is empty" << endl; return -1; }
        return rearNode->data;
    }

    bool contains(int value) const {
        for (Node* walk = frontNode; walk != NULL; walk = walk->next)
            if (walk->data == value) return true;
        return false;
    }

    void display() const {
        cout << "front -> ";
        for (Node* walk = frontNode; walk != NULL; walk = walk->next) cout << walk->data << " ";
        cout << "<- rear" << endl;
    }
};

int main() {
    LinkedQueue queue;

    for (int i = 10; i <= 40; i += 10) queue.enqueue(i);
    cout << "after enqueues: "; queue.display();
    cout << "front / rear  : " << queue.front() << " / " << queue.rear() << endl;

    cout << "dequeue       : " << queue.dequeue() << endl;
    cout << "after dequeue : "; queue.display();
    cout << "size          : " << queue.size() << endl;

    queue.enqueue(50);
    cout << "after enqueue : "; queue.display();

    while (!queue.isEmpty()) cout << "drained       : " << queue.dequeue() << endl;
    cout << (queue.contains(30) ? "30 found in queue" : "30 not found in queue") << endl;
    queue.dequeue();                 // empty message
    system("pause");
    return 0;
}
