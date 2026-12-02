// KEYWORDS: print spooler queue document jobs fifo printer linked list
// Print spooler queue
// Scenario: Print spooler queue. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class SpoolQueueNode {
public:
    int data;
    SpoolQueueNode* next;

    SpoolQueueNode(int value) {
        data = value;
        next = NULL;
    }
};

class SpoolQueue {
private:
    SpoolQueueNode* frontNode;
    SpoolQueueNode* rearNode;
    int count;

public:
    SpoolQueue() {
        // frontNode is served first, rearNode is where new items join.
        frontNode = NULL;
        rearNode = NULL;
        count = 0;
    }

    ~SpoolQueue() {
        while (!isEmpty()) {
            dequeue();
        }
    }

    bool isEmpty() {
        return frontNode == NULL;
    }

    void enqueue(int value) {
        SpoolQueueNode* fresh = new SpoolQueueNode(value);
        if (isEmpty()) {
            frontNode = rearNode = fresh;
        } else {
            rearNode->next = fresh;
            rearNode = fresh;
        }
        count++;
    }

    int dequeue() {
        if (isEmpty()) {
            cout << "Queue Underflow: the queue is empty" << endl;
            return 0;
        }
        SpoolQueueNode* old = frontNode;
        int value = old->data;
        frontNode = frontNode->next;
        if (frontNode == NULL) {
            rearNode = NULL;
        }
        delete old;
        count--;
        return value;
    }

    int front() {
        if (isEmpty()) {
            cout << "Queue Underflow: nothing at the front" << endl;
            return 0;
        }
        return frontNode->data;
    }

    int size() {
        return count;
    }

    void display() {
        if (isEmpty()) {
            cout << "Queue is empty" << endl;
            return;
        }
        cout << "Queue from front to rear: ";
        SpoolQueueNode* walk = frontNode;
        while (walk != NULL) {
            cout << walk->data << " ";
            walk = walk->next;
        }
        cout << endl;
    }
};

int main() {
    SpoolQueue queue;

    queue.enqueue(701);
    queue.enqueue(702);
    queue.enqueue(703);
    queue.display();

    cout << "Front item: " << queue.front() << endl;
    cout << "Dequeued: " << queue.dequeue() << endl;
    cout << "Size now: " << queue.size() << endl;
    queue.display();

    while (!queue.isEmpty()) {
        queue.dequeue();
    }
    queue.dequeue();

    system("pause");
    return 0;
}
