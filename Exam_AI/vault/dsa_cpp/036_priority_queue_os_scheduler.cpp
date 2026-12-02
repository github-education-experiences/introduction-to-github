// KEYWORDS: operating system scheduler cpu process priority preemptive queue
// CPU scheduler by priority
// Scenario: CPU scheduler by priority. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class PrioritySchedulerNode {
public:
    int item;
    int priority;
    PrioritySchedulerNode* next;

    PrioritySchedulerNode(int value, int level) {
        item = value;
        priority = level;
        next = NULL;
    }
};

class PriorityScheduler {
private:
    PrioritySchedulerNode* frontNode;
    int count;

public:
    PriorityScheduler() {
        // The list stays sorted by priority: highest priority sits at the front.
        frontNode = NULL;
        count = 0;
    }

    ~PriorityScheduler() {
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
        PrioritySchedulerNode* fresh = new PrioritySchedulerNode(value, priority);
        if (isEmpty() || priority > frontNode->priority) {
            fresh->next = frontNode;
            frontNode = fresh;
        } else {
            PrioritySchedulerNode* walk = frontNode;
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
        PrioritySchedulerNode* old = frontNode;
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
        PrioritySchedulerNode* walk = frontNode;
        while (walk != NULL) {
            cout << walk->item << ":" << walk->priority << "  ";
            walk = walk->next;
        }
        cout << endl;
    }
};

int main() {
    PriorityScheduler queue;

    queue.enqueue(1001, 2);
    queue.enqueue(1002, 5);
    queue.enqueue(1003, 1);
    queue.display();

    cout << "Highest priority waiting: " << queue.highestPriority() << endl;
    cout << "Served first: " << queue.dequeue() << endl;
    queue.enqueue(1004, 4);
    queue.display();

    while (!queue.isEmpty()) {
        cout << "Served: " << queue.dequeue() << endl;
    }
    queue.dequeue();

    system("pause");
    return 0;
}
