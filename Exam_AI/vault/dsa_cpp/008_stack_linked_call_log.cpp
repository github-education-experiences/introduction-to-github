// KEYWORDS: call log stack linked list dynamic push pop lifo
// Call log stack with dynamic records
// Scenario: Call log stack with dynamic records. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

class CallStackNode {
public:
    string data;
    CallStackNode* next;

    CallStackNode(string value) {
        data = value;
        next = NULL;
    }
};

class CallStack {
private:
    CallStackNode* topNode;
    int count;

public:
    CallStack() {
        // A linked stack has no fixed size, so there is no overflow case.
        topNode = NULL;
        count = 0;
    }

    ~CallStack() {
        while (!isEmpty()) {
            pop();
        }
    }

    bool isEmpty() {
        return topNode == NULL;
    }

    void push(string value) {
        CallStackNode* fresh = new CallStackNode(value);
        fresh->next = topNode;
        topNode = fresh;
        count++;
    }

    string pop() {
        if (isEmpty()) {
            cout << "Stack Underflow: the stack is empty" << endl;
            return "";
        }
        CallStackNode* old = topNode;
        string value = old->data;
        topNode = topNode->next;
        delete old;
        count--;
        return value;
    }

    string peek() {
        if (isEmpty()) {
            cout << "Stack Underflow: nothing to peek" << endl;
            return "";
        }
        return topNode->data;
    }

    int size() {
        return count;
    }

    void display() {
        if (isEmpty()) {
            cout << "Stack is empty" << endl;
            return;
        }
        cout << "Stack from top to bottom: ";
        CallStackNode* walk = topNode;
        while (walk != NULL) {
            cout << walk->data << " ";
            walk = walk->next;
        }
        cout << endl;
    }
};

int main() {
    CallStack stack;

    stack.push("Ali");
    stack.push("Sara");
    stack.push("Bilal");
    stack.display();

    cout << "Top item: " << stack.peek() << endl;
    cout << "Popped: " << stack.pop() << endl;
    cout << "Size now: " << stack.size() << endl;
    stack.display();

    // Drain the stack and pop once more to show the underflow message.
    while (!stack.isEmpty()) {
        stack.pop();
    }
    stack.pop();

    system("pause");
    return 0;
}
