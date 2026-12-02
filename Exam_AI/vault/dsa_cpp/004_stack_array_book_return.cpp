// KEYWORDS: library book return pile stack push pop lifo shelf
// Returned books pile in a library
// Scenario: Returned books pile in a library. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int CAPACITY = 12;

class BookStack {
private:
    int items[CAPACITY];
    int topIndex;

public:
    BookStack() {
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
    BookStack stack;

    stack.push(201);
    stack.push(202);
    stack.push(203);
    stack.display();

    cout << "Top item: " << stack.peek() << endl;
    cout << "Popped: " << stack.pop() << endl;
    stack.display();

    // Push until the array is full so the overflow message is shown.
    for (int i = 0; i < CAPACITY; i++) {
        stack.push(204 + i);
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
