// KEYWORDS: playlist song deque add front back remove music
// Music playlist with both end edits
// Scenario: Music playlist with both end edits. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

const int CAPACITY = 8;

class Playlist {
private:
    string items[CAPACITY];
    int frontIndex;
    int rearIndex;
    int count;

public:
    Playlist() {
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

    void pushBack(string value) {
        if (isFull()) {
            cout << "Deque Overflow: the deque is full" << endl;
            return;
        }
        rearIndex = (rearIndex + 1) % CAPACITY;
        items[rearIndex] = value;
        count++;
    }

    void pushFront(string value) {
        if (isFull()) {
            cout << "Deque Overflow: the deque is full" << endl;
            return;
        }
        frontIndex = (frontIndex - 1 + CAPACITY) % CAPACITY;
        items[frontIndex] = value;
        count++;
    }

    string popFront() {
        if (isEmpty()) {
            cout << "Deque Underflow: the deque is empty" << endl;
            return "";
        }
        string value = items[frontIndex];
        frontIndex = (frontIndex + 1) % CAPACITY;
        count--;
        return value;
    }

    string popBack() {
        if (isEmpty()) {
            cout << "Deque Underflow: the deque is empty" << endl;
            return "";
        }
        string value = items[rearIndex];
        rearIndex = (rearIndex - 1 + CAPACITY) % CAPACITY;
        count--;
        return value;
    }

    string front() {
        if (isEmpty()) {
            cout << "Deque Underflow: nothing at the front" << endl;
            return "";
        }
        return items[frontIndex];
    }

    string back() {
        if (isEmpty()) {
            cout << "Deque Underflow: nothing at the back" << endl;
            return "";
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
    Playlist deque;

    deque.pushBack("song1");
    deque.pushBack("song2");
    deque.pushFront("song3");
    deque.display();

    cout << "Front: " << deque.front() << "  Back: " << deque.back() << endl;
    cout << "Popped front: " << deque.popFront() << endl;
    cout << "Popped back: " << deque.popBack() << endl;
    deque.display();

    // Fill both ends until the array is full to show the overflow message.
    for (int i = 0; i < CAPACITY; i++) {
        if (i % 2 == 0) {
            deque.pushBack("song4");
        } else {
            deque.pushFront("song4");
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
