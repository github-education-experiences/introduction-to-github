// KEYWORDS: printer job queue spool document fifo waiting
// Printer job queue
// Scenario: Printer job queue. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int CAPACITY = 8;

class PrintQueue {
private:
    int items[CAPACITY];
    int frontIndex;
    int rearIndex;
    int count;

public:
    PrintQueue() {
        // frontIndex is the oldest item, rearIndex the newest; count tells us
        // when the circular array is full without wasting one slot.
        frontIndex = 0;
        rearIndex = -1;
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
            cout << "Queue Overflow: cannot enqueue " << value << ", the queue is full" << endl;
            return;
        }
        rearIndex = (rearIndex + 1) % CAPACITY;
        items[rearIndex] = value;
        count++;
    }

    int dequeue() {
        if (isEmpty()) {
            cout << "Queue Underflow: the queue is empty" << endl;
            return 0;
        }
        int value = items[frontIndex];
        frontIndex = (frontIndex + 1) % CAPACITY;
        count--;
        return value;
    }

    int front() {
        if (isEmpty()) {
            cout << "Queue Underflow: nothing at the front" << endl;
            return 0;
        }
        return items[frontIndex];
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
        int index = frontIndex;
        for (int i = 0; i < count; i++) {
            cout << items[index] << " ";
            index = (index + 1) % CAPACITY;
        }
        cout << endl;
    }
};

int main() {
    PrintQueue queue;

    queue.enqueue(101);
    queue.enqueue(102);
    queue.enqueue(103);
    queue.display();

    cout << "Front item: " << queue.front() << endl;
    cout << "Dequeued: " << queue.dequeue() << endl;
    queue.display();

    // Fill the circular array to prove the rear wraps around.
    for (int i = 0; i < CAPACITY; i++) {
        queue.enqueue(104 + i);
    }
    cout << "Size after filling: " << queue.size() << endl;

    while (!queue.isEmpty()) {
        queue.dequeue();
    }
    queue.dequeue();

    system("pause");
    return 0;
}
