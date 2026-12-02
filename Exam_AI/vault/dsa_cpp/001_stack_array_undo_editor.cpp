// KEYWORDS: undo redo editor text typing command history stack lifo
// Undo stack for a text editor
// Scenario: Undo stack for a text editor. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

const int CAPACITY = 8;

class UndoStack {
private:
    string items[CAPACITY];
    int topIndex;

public:
    UndoStack() {
        // topIndex points at the newest item; -1 means nothing is stored.
        topIndex = -1;
    }

    bool isEmpty() {
        return topIndex == -1;
    }

    bool isFull() {
        return topIndex == CAPACITY - 1;
    }

    void push(string value) {
        // The full check happens before the write, never after it.
        if (isFull()) {
            cout << "Stack Overflow: cannot push " << value << ", the stack is full" << endl;
            return;
        }
        topIndex++;
        items[topIndex] = value;
    }

    string pop() {
        if (isEmpty()) {
            cout << "Stack Underflow: the stack is empty" << endl;
            return "";
        }
        string value = items[topIndex];
        topIndex--;
        return value;
    }

    string peek() {
        if (isEmpty()) {
            cout << "Stack Underflow: nothing to peek" << endl;
            return "";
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
    UndoStack stack;

    stack.push("typed A");
    stack.push("typed B");
    stack.push("typed C");
    stack.display();

    cout << "Top item: " << stack.peek() << endl;
    cout << "Popped: " << stack.pop() << endl;
    stack.display();

    // Push until the array is full so the overflow message is shown.
    for (int i = 0; i < CAPACITY; i++) {
        stack.push("typed D");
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
