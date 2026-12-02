// KEYWORDS: courier delivery parcel queue linked list fifo dispatch
// Courier delivery queue
// Scenario: Courier delivery queue. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class ParcelQueueNode {
public:
    int data;
    ParcelQueueNode* next;

    ParcelQueueNode(int value) {
        data = value;
        next = NULL;
    }
};

class ParcelQueue {
private:
    ParcelQueueNode* frontNode;
    ParcelQueueNode* rearNode;
    int count;

public:
    ParcelQueue() {
        // frontNode is served first, rearNode is where new items join.
        frontNode = NULL;
        rearNode = NULL;
        count = 0;
    }

    ~ParcelQueue() {
        while (!isEmpty()) {
            dequeue();
        }
    }

    bool isEmpty() {
        return frontNode == NULL;
    }

    void enqueue(int value) {
        ParcelQueueNode* fresh = new ParcelQueueNode(value);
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
        ParcelQueueNode* old = frontNode;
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
        ParcelQueueNode* walk = frontNode;
        while (walk != NULL) {
            cout << walk->data << " ";
            walk = walk->next;
        }
        cout << endl;
    }
};

int main() {
    ParcelQueue queue;

    queue.enqueue(501);
    queue.enqueue(502);
    queue.enqueue(503);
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
