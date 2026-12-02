// KEYWORDS: railway ticket counter queue passenger fifo waiting
// Railway ticket counter queue
// Scenario: Railway ticket counter queue. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

const int CAPACITY = 7;

class TicketQueue {
private:
    string items[CAPACITY];
    int frontIndex;
    int rearIndex;
    int count;

public:
    TicketQueue() {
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

    void enqueue(string value) {
        if (isFull()) {
            cout << "Queue Overflow: cannot enqueue " << value << ", the queue is full" << endl;
            return;
        }
        rearIndex = (rearIndex + 1) % CAPACITY;
        items[rearIndex] = value;
        count++;
    }

    string dequeue() {
        if (isEmpty()) {
            cout << "Queue Underflow: the queue is empty" << endl;
            return "";
        }
        string value = items[frontIndex];
        frontIndex = (frontIndex + 1) % CAPACITY;
        count--;
        return value;
    }

    string front() {
        if (isEmpty()) {
            cout << "Queue Underflow: nothing at the front" << endl;
            return "";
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
    TicketQueue queue;

    queue.enqueue("P-101");
    queue.enqueue("P-102");
    queue.enqueue("P-103");
    queue.display();

    cout << "Front item: " << queue.front() << endl;
    cout << "Dequeued: " << queue.dequeue() << endl;
    queue.display();

    // Fill the circular array to prove the rear wraps around.
    for (int i = 0; i < CAPACITY; i++) {
        queue.enqueue("P-104");
    }
    cout << "Size after filling: " << queue.size() << endl;

    while (!queue.isEmpty()) {
        queue.dequeue();
    }
    queue.dequeue();

    system("pause");
    return 0;
}
