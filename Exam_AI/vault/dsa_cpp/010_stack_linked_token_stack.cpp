// KEYWORDS: token stack compiler linked list push pop peek underflow
// Token stack for a compiler
// Scenario: Token stack for a compiler. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class TokenStackNode {
public:
    int data;
    TokenStackNode* next;

    TokenStackNode(int value) {
        data = value;
        next = NULL;
    }
};

class TokenStack {
private:
    TokenStackNode* topNode;
    int count;

public:
    TokenStack() {
        // A linked stack has no fixed size, so there is no overflow case.
        topNode = NULL;
        count = 0;
    }

    ~TokenStack() {
        while (!isEmpty()) {
            pop();
        }
    }

    bool isEmpty() {
        return topNode == NULL;
    }

    void push(int value) {
        TokenStackNode* fresh = new TokenStackNode(value);
        fresh->next = topNode;
        topNode = fresh;
        count++;
    }

    int pop() {
        if (isEmpty()) {
            cout << "Stack Underflow: the stack is empty" << endl;
            return 0;
        }
        TokenStackNode* old = topNode;
        int value = old->data;
        topNode = topNode->next;
        delete old;
        count--;
        return value;
    }

    int peek() {
        if (isEmpty()) {
            cout << "Stack Underflow: nothing to peek" << endl;
            return 0;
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
        TokenStackNode* walk = topNode;
        while (walk != NULL) {
            cout << walk->data << " ";
            walk = walk->next;
        }
        cout << endl;
    }
};

int main() {
    TokenStack stack;

    stack.push(11);
    stack.push(22);
    stack.push(33);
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
