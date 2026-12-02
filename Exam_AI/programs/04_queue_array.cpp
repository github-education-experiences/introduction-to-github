// TEMPLATE: circular queue using an array (FIFO, no shifting)
// Keywords: queue, enqueue, dequeue, front, rear, circular queue, FIFO, ring buffer
// No scenario: complete class plus main() exercising every operation.
#include <iostream>
using namespace std;

const int CAPACITY = 8;

class Queue {
private:
    int data[CAPACITY];
    int frontIndex;
    int rearIndex;
    int count;

public:
    Queue() { frontIndex = 0; rearIndex = -1; count = 0; }

    bool isEmpty() const { return count == 0; }
    bool isFull()  const { return count == CAPACITY; }
    int  size()    const { return count; }

    void enqueue(int value) {
        if (isFull()) { cout << "Queue is full, " << value << " rejected" << endl; return; }
        rearIndex = (rearIndex + 1) % CAPACITY;
        data[rearIndex] = value;
        count++;
    }

    int dequeue() {
        if (isEmpty()) { cout << "Queue is empty" << endl; return -1; }
        int value = data[frontIndex];
        frontIndex = (frontIndex + 1) % CAPACITY;
        count--;
        return value;
    }

    int front() const {
        if (isEmpty()) { cout << "Queue is empty" << endl; return -1; }
        return data[frontIndex];
    }

    int rear() const {
        if (isEmpty()) { cout << "Queue is empty" << endl; return -1; }
        return data[rearIndex];
    }

    void display() const {           // front first, wrapping as stored
        cout << "front -> ";
        for (int i = 0; i < count; i++) cout << data[(frontIndex + i) % CAPACITY] << " ";
        cout << "<- rear" << endl;
    }
};

int main() {
    Queue queue;

    for (int i = 10; i <= 50; i += 10) queue.enqueue(i);
    cout << "after enqueues: "; queue.display();
    cout << "front / rear  : " << queue.front() << " / " << queue.rear() << endl;

    cout << "dequeue       : " << queue.dequeue() << endl;
    cout << "after dequeue : "; queue.display();

    // fill the ring again: the freed slot at the front is reused
    for (int i = 60; i <= 90; i += 10) queue.enqueue(i);
    cout << "after refill  : "; queue.display();
    cout << "size          : " << queue.size() << endl;

    queue.enqueue(999);              // full message
    while (!queue.isEmpty()) cout << "drained       : " << queue.dequeue() << endl;
    queue.dequeue();                 // empty message
    system("pause");
    return 0;
}
