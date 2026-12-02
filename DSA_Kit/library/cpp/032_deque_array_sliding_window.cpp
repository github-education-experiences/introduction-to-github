// KEYWORDS: sensor reading deque sliding window front back buffer
// Sliding window of sensor readings
// Scenario: Sliding window of sensor readings. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int CAPACITY = 10;

class SensorWindow {
private:
    int items[CAPACITY];
    int frontIndex;
    int rearIndex;
    int count;

public:
    SensorWindow() {
        // A double ended queue grows at either end, so both indices move.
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

    void pushBack(int value) {
        if (isFull()) {
            cout << "Deque Overflow: the deque is full" << endl;
            return;
        }
        rearIndex = (rearIndex + 1) % CAPACITY;
        items[rearIndex] = value;
        count++;
    }

    void pushFront(int value) {
        if (isFull()) {
            cout << "Deque Overflow: the deque is full" << endl;
            return;
        }
        frontIndex = (frontIndex - 1 + CAPACITY) % CAPACITY;
        items[frontIndex] = value;
        count++;
    }

    int popFront() {
        if (isEmpty()) {
            cout << "Deque Underflow: the deque is empty" << endl;
            return 0;
        }
        int value = items[frontIndex];
        frontIndex = (frontIndex + 1) % CAPACITY;
        count--;
        return value;
    }

    int popBack() {
        if (isEmpty()) {
            cout << "Deque Underflow: the deque is empty" << endl;
            return 0;
        }
        int value = items[rearIndex];
        rearIndex = (rearIndex - 1 + CAPACITY) % CAPACITY;
        count--;
        return value;
    }

    int front() {
        if (isEmpty()) {
            cout << "Deque Underflow: nothing at the front" << endl;
            return 0;
        }
        return items[frontIndex];
    }

    int back() {
        if (isEmpty()) {
            cout << "Deque Underflow: nothing at the back" << endl;
            return 0;
        }
        return items[rearIndex];
    }

    int size() {
        return count;
    }

    void display() {
        if (isEmpty()) {
            cout << "Deque is empty" << endl;
            return;
        }
        cout << "Deque from front to back: ";
        int index = frontIndex;
        for (int i = 0; i < count; i++) {
            cout << items[index] << " ";
            index = (index + 1) % CAPACITY;
        }
        cout << endl;
    }
};

int main() {
    SensorWindow deque;

    deque.pushBack(31);
    deque.pushBack(32);
    deque.pushFront(33);
    deque.display();

    cout << "Front: " << deque.front() << "  Back: " << deque.back() << endl;
    cout << "Popped front: " << deque.popFront() << endl;
    cout << "Popped back: " << deque.popBack() << endl;
    deque.display();

    // Fill both ends until the array is full to show the overflow message.
    for (int i = 0; i < CAPACITY; i++) {
        if (i % 2 == 0) {
            deque.pushBack(34 + i);
        } else {
            deque.pushFront(34 + i);
        }
    }
    deque.display();

    while (!deque.isEmpty()) {
        deque.popFront();
    }
    deque.popFront();

    system("pause");
    return 0;
}
