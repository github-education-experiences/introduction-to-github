// KEYWORDS: parking car lane stack push pop lifo overflow
// Cars in a single lane parking stack
// Scenario: Cars in a single lane parking stack. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int CAPACITY = 6;

class CarStack {
private:
    int items[CAPACITY];
    int topIndex;

public:
    CarStack() {
        // topIndex points at the newest item; -1 means nothing is stored.
        topIndex = -1;
    }

    bool isEmpty() {
        return topIndex == -1;
    }

    bool isFull() {
        return topIndex == CAPACITY - 1;
    }

    void push(int value) {
        // The full check happens before the write, never after it.
        if (isFull()) {
            cout << "Stack Overflow: cannot push " << value << ", the stack is full" << endl;
            return;
        }
        topIndex++;
        items[topIndex] = value;
    }

    int pop() {
        if (isEmpty()) {
            cout << "Stack Underflow: the stack is empty" << endl;
            return 0;
        }
        int value = items[topIndex];
        topIndex--;
        return value;
    }

    int peek() {
        if (isEmpty()) {
            cout << "Stack Underflow: nothing to peek" << endl;
            return 0;
        }
        return items[topIndex];
    }

    int size() {
        return topIndex + 1;
    }

    void display() {
        if (isEmpty()) {
            cout << "Stack is empty" << endl;
            return;
        }
        cout << "Stack from top to bottom: ";
        for (int i = topIndex; i >= 0; i--) {
            cout << items[i] << " ";
        }
        cout << endl;
    }
};

int main() {
    CarStack stack;

    stack.push(701);
    stack.push(702);
    stack.push(703);
    stack.display();

    cout << "Top item: " << stack.peek() << endl;
    cout << "Popped: " << stack.pop() << endl;
    stack.display();

    // Push until the array is full so the overflow message is shown.
    for (int i = 0; i < CAPACITY; i++) {
        stack.push(704 + i);
    }
    cout << "Size after filling: " << stack.size() << endl;

    // Empty the stack, then pop once more to show underflow.
    while (!stack.isEmpty()) {
        stack.pop();
    }
    stack.pop();

    system("pause");
    return 0;
}
