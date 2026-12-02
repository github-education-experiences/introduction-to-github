// KEYWORDS: queue two stacks enqueue dequeue fifo implementation lab
// Queue built from two stacks
// Scenario: Queue built from two stacks. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int CAPACITY = 10;

class TwoStackQueue {
private:
    int inbox[CAPACITY];
    int outbox[CAPACITY];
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

    void enqueue(int value) {
        if (isFull()) {
            cout << "Queue Overflow: the queue is full" << endl;
            return;
        }
        inTop++;
        inbox[inTop] = value;
        count++;
    }

    int dequeue() {
        if (isEmpty()) {
            cout << "Queue Underflow: the queue is empty" << endl;
            return 0;
        }
        if (outTop == -1) {
            shift();
        }
        int value = outbox[outTop];
        outTop--;
        count--;
        return value;
    }

    int front() {
        if (isEmpty()) {
            cout << "Queue Underflow: nothing at the front" << endl;
            return 0;
        }
        if (outTop == -1) {
            shift();
        }
        if (outTop >= 0) {
            return outbox[outTop];
        }
        return 0;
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

    queue.enqueue(11);
    queue.enqueue(22);
    queue.enqueue(33);
    queue.display();
    cout << "Front: " << queue.front() << endl;
    cout << "Dequeued: " << queue.dequeue() << endl;
    queue.enqueue(44);
    queue.display();

    while (!queue.isEmpty()) {
        queue.dequeue();
    }
    queue.dequeue();

    system("pause");
    return 0;
}
