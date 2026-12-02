// KEYWORDS: call centre queue linked list waiting customer fifo
// Call centre waiting queue
// Scenario: Call centre waiting queue. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

class CallQueueNode {
public:
    string data;
    CallQueueNode* next;

    CallQueueNode(string value) {
        data = value;
        next = NULL;
    }
};

class CallQueue {
private:
    CallQueueNode* frontNode;
    CallQueueNode* rearNode;
    int count;

public:
    CallQueue() {
        // frontNode is served first, rearNode is where new items join.
        frontNode = NULL;
        rearNode = NULL;
        count = 0;
    }

    ~CallQueue() {
        while (!isEmpty()) {
            dequeue();
        }
    }

    bool isEmpty() {
        return frontNode == NULL;
    }

    void enqueue(string value) {
        CallQueueNode* fresh = new CallQueueNode(value);
        if (isEmpty()) {
            frontNode = rearNode = fresh;
        } else {
            rearNode->next = fresh;
            rearNode = fresh;
        }
        count++;
    }

    string dequeue() {
        if (isEmpty()) {
            cout << "Queue Underflow: the queue is empty" << endl;
            return "";
        }
        CallQueueNode* old = frontNode;
        string value = old->data;
        frontNode = frontNode->next;
        if (frontNode == NULL) {
            rearNode = NULL;
        }
        delete old;
        count--;
        return value;
    }

    string front() {
        if (isEmpty()) {
            cout << "Queue Underflow: nothing at the front" << endl;
            return "";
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
        CallQueueNode* walk = frontNode;
        while (walk != NULL) {
            cout << walk->data << " ";
            walk = walk->next;
        }
        cout << endl;
    }
};

int main() {
    CallQueue queue;

    queue.enqueue("Ali");
    queue.enqueue("Sara");
    queue.enqueue("Bilal");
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
