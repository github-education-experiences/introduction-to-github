// KEYWORDS: hospital emergency triage priority patient critical severity queue
// Hospital emergency triage
// Scenario: Hospital emergency triage. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

class TriageQueueNode {
public:
    string item;
    int priority;
    TriageQueueNode* next;

    TriageQueueNode(string value, int level) {
        item = value;
        priority = level;
        next = NULL;
    }
};

class TriageQueue {
private:
    TriageQueueNode* frontNode;
    int count;

public:
    TriageQueue() {
        // The list stays sorted by priority: highest priority sits at the front.
        frontNode = NULL;
        count = 0;
    }

    ~TriageQueue() {
        while (!isEmpty()) {
            dequeue();
        }
    }

    bool isEmpty() {
        return frontNode == NULL;
    }

    void enqueue(string value, int priority) {
        if (priority < 0) {
            cout << "Invalid priority: use 0 or more" << endl;
            return;
        }
        TriageQueueNode* fresh = new TriageQueueNode(value, priority);
        if (isEmpty() || priority > frontNode->priority) {
            fresh->next = frontNode;
            frontNode = fresh;
        } else {
            TriageQueueNode* walk = frontNode;
            while (walk->next != NULL && walk->next->priority >= priority) {
                walk = walk->next;
            }
            fresh->next = walk->next;
            walk->next = fresh;
        }
        count++;
    }

    string dequeue() {
        if (isEmpty()) {
            cout << "Queue Underflow: no job waiting" << endl;
            return "";
        }
        TriageQueueNode* old = frontNode;
        string value = old->item;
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
        TriageQueueNode* walk = frontNode;
        while (walk != NULL) {
            cout << walk->item << ":" << walk->priority << "  ";
            walk = walk->next;
        }
        cout << endl;
    }
};

int main() {
    TriageQueue queue;

    queue.enqueue("chest pain", 2);
    queue.enqueue("fracture", 5);
    queue.enqueue("fever", 1);
    queue.display();

    cout << "Highest priority waiting: " << queue.highestPriority() << endl;
    cout << "Served first: " << queue.dequeue() << endl;
    queue.enqueue("accident", 4);
    queue.display();

    while (!queue.isEmpty()) {
        cout << "Served: " << queue.dequeue() << endl;
    }
    queue.dequeue();

    system("pause");
    return 0;
}
