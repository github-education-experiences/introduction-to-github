// KEYWORDS: undo stack linked list unlimited dynamic editor
// Unlimited undo stack
// Scenario: Unlimited undo stack. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

class ActionStackNode {
public:
    string data;
    ActionStackNode* next;

    ActionStackNode(string value) {
        data = value;
        next = NULL;
    }
};

class ActionStack {
private:
    ActionStackNode* topNode;
    int count;

public:
    ActionStack() {
        // A linked stack has no fixed size, so there is no overflow case.
        topNode = NULL;
        count = 0;
    }

    ~ActionStack() {
        while (!isEmpty()) {
            pop();
        }
    }

    bool isEmpty() {
        return topNode == NULL;
    }

    void push(string value) {
        ActionStackNode* fresh = new ActionStackNode(value);
        fresh->next = topNode;
        topNode = fresh;
        count++;
    }

    string pop() {
        if (isEmpty()) {
            cout << "Stack Underflow: the stack is empty" << endl;
            return "";
        }
        ActionStackNode* old = topNode;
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
        ActionStackNode* walk = topNode;
        while (walk != NULL) {
            cout << walk->data << " ";
            walk = walk->next;
        }
        cout << endl;
    }
};

int main() {
    ActionStack stack;

    stack.push("save");
    stack.push("delete");
    stack.push("paste");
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
