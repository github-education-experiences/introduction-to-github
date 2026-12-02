// KEYWORDS: queue two stacks customer line fifo enqueue dequeue
// Customer line with two stacks
// Scenario: Customer line with two stacks. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

const int CAPACITY = 10;

class TwoStackQueue {
private:
    string inbox[CAPACITY];
    string outbox[CAPACITY];
    int inTop;
    int outTop;
    int count;

    void shift() {
        // Move everything across only when the outbox is empty: O(1) per item.
        while (inTop >= 0) {
            outTop++;
            outbox[outTop] = inbox[inTop];
            inTop--;
        }
    }

public:
    TwoStackQueue() {
        inTop = -1;
        outTop = -1;
        count = 0;
    }

    bool isEmpty() {
        return count == 0;
    }

    bool isFull() {
        return count == CAPACITY;
    }

    void enqueue(string value) {
        if (isFull()) {
            cout << "Queue Overflow: the queue is full" << endl;
            return;
        }
        inTop++;
        inbox[inTop] = value;
        count++;
    }

    string dequeue() {
        if (isEmpty()) {
            cout << "Queue Underflow: the queue is empty" << endl;
            return "";
        }
        if (outTop == -1) {
            shift();
        }
        string value = outbox[outTop];
        outTop--;
        count--;
        return value;
    }

    string front() {
        if (isEmpty()) {
            cout << "Queue Underflow: nothing at the front" << endl;
            return "";
        }
        if (outTop == -1) {
            shift();
        }
        if (outTop >= 0) {
            return outbox[outTop];
        }
        return "";
    }

    void display() {
        if (isEmpty()) {
            cout << "Queue is empty" << endl;
            return;
        }
        cout << "Queue from front to rear: ";
        for (int i = outTop; i >= 0; i--) {
            cout << outbox[i] << " ";
        }
        for (int i = 0; i <= inTop; i++) {
            cout << inbox[i] << " ";
        }
        cout << endl;
    }
};

int main() {
    TwoStackQueue queue;

    queue.enqueue("Ali");
    queue.enqueue("Sara");
    queue.enqueue("Bilal");
    queue.display();
    cout << "Front: " << queue.front() << endl;
    cout << "Dequeued: " << queue.dequeue() << endl;
    queue.enqueue("Hina");
    queue.display();

    while (!queue.isEmpty()) {
        queue.dequeue();
    }
    queue.dequeue();

    system("pause");
    return 0;
}
