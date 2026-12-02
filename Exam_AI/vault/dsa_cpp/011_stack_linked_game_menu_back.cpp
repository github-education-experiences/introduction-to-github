// KEYWORDS: game menu back stack dynamic linked list navigation
// Back stack for a game menu
// Scenario: Back stack for a game menu. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

class MenuStackNode {
public:
    string data;
    MenuStackNode* next;

    MenuStackNode(string value) {
        data = value;
        next = NULL;
    }
};

class MenuStack {
private:
    MenuStackNode* topNode;
    int count;

public:
    MenuStack() {
        // A linked stack has no fixed size, so there is no overflow case.
        topNode = NULL;
        count = 0;
    }

    ~MenuStack() {
        while (!isEmpty()) {
            pop();
        }
    }

    bool isEmpty() {
        return topNode == NULL;
    }

    void push(string value) {
        MenuStackNode* fresh = new MenuStackNode(value);
        fresh->next = topNode;
        topNode = fresh;
        count++;
    }

    string pop() {
        if (isEmpty()) {
            cout << "Stack Underflow: the stack is empty" << endl;
            return "";
        }
        MenuStackNode* old = topNode;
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
        MenuStackNode* walk = topNode;
        while (walk != NULL) {
            cout << walk->data << " ";
            walk = walk->next;
        }
        cout << endl;
    }
};

int main() {
    MenuStack stack;

    stack.push("main");
    stack.push("play");
    stack.push("settings");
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
