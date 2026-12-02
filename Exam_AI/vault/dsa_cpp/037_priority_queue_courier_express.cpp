// KEYWORDS: courier parcel express priority delivery queue urgent
// Courier express parcels with a priority queue
// Scenario: Courier express parcels with a priority queue. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class DeliveryQueueNode {
public:
    int item;
    int priority;
    DeliveryQueueNode* next;

    DeliveryQueueNode(int value, int level) {
        item = value;
        priority = level;
        next = NULL;
    }
};

class DeliveryQueue {
private:
    DeliveryQueueNode* frontNode;
    int count;

public:
    DeliveryQueue() {
        // The list stays sorted by priority: highest priority sits at the front.
        frontNode = NULL;
        count = 0;
    }

    ~DeliveryQueue() {
        while (!isEmpty()) {
            dequeue();
        }
    }

    bool isEmpty() {
        return frontNode == NULL;
    }

    void enqueue(int value, int priority) {
        if (priority < 0) {
            cout << "Invalid priority: use 0 or more" << endl;
            return;
        }
        DeliveryQueueNode* fresh = new DeliveryQueueNode(value, priority);
        if (isEmpty() || priority > frontNode->priority) {
            fresh->next = frontNode;
            frontNode = fresh;
        } else {
            DeliveryQueueNode* walk = frontNode;
            while (walk->next != NULL && walk->next->priority >= priority) {
                walk = walk->next;
            }
            fresh->next = walk->next;
            walk->next = fresh;
        }
        count++;
    }

    int dequeue() {
        if (isEmpty()) {
            cout << "Queue Underflow: no job waiting" << endl;
            return 0;
        }
        DeliveryQueueNode* old = frontNode;
        int value = old->item;
        frontNode = frontNode->next;
        delete old;
        count--;
        return value;
    }

    int highestPriority() {
        if (isEmpty()) {
            cout << "Queue is empty, no priority available" << endl;
            return -1;
        }
        return frontNode->priority;
    }

    int size() {
        return count;
    }

    void display() {
        if (isEmpty()) {
            cout << "Priority queue is empty" << endl;
            return;
        }
        cout << "Waiting (item:priority): ";
        DeliveryQueueNode* walk = frontNode;
        while (walk != NULL) {
            cout << walk->item << ":" << walk->priority << "  ";
            walk = walk->next;
        }
        cout << endl;
    }
};

int main() {
    DeliveryQueue queue;

    queue.enqueue(501, 2);
    queue.enqueue(502, 5);
    queue.enqueue(503, 1);
    queue.display();

    cout << "Highest priority waiting: " << queue.highestPriority() << endl;
    cout << "Served first: " << queue.dequeue() << endl;
    queue.enqueue(504, 4);
    queue.display();

    while (!queue.isEmpty()) {
        cout << "Served: " << queue.dequeue() << endl;
    }
    queue.dequeue();

    system("pause");
    return 0;
}
