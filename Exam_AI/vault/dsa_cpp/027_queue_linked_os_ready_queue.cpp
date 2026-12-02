// KEYWORDS: operating system process ready queue scheduling fifo linked
// Operating system ready queue
// Scenario: Operating system ready queue. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class ProcessQueueNode {
public:
    int data;
    ProcessQueueNode* next;

    ProcessQueueNode(int value) {
        data = value;
        next = NULL;
    }
};

class ProcessQueue {
private:
    ProcessQueueNode* frontNode;
    ProcessQueueNode* rearNode;
    int count;

public:
    ProcessQueue() {
        // frontNode is served first, rearNode is where new items join.
        frontNode = NULL;
        rearNode = NULL;
        count = 0;
    }

    ~ProcessQueue() {
        while (!isEmpty()) {
            dequeue();
        }
    }

    bool isEmpty() {
        return frontNode == NULL;
    }

    void enqueue(int value) {
        ProcessQueueNode* fresh = new ProcessQueueNode(value);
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
        ProcessQueueNode* old = frontNode;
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
        ProcessQueueNode* walk = frontNode;
        while (walk != NULL) {
            cout << walk->data << " ";
            walk = walk->next;
        }
        cout << endl;
    }
};

int main() {
    ProcessQueue queue;

    queue.enqueue(1001);
    queue.enqueue(1002);
    queue.enqueue(1003);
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
