// TEMPLATE: stack using an array (LIFO)
// Keywords: stack, push, pop, peek, top, isEmpty, isFull, LIFO, array stack
// No scenario: complete class plus main() exercising every operation.
#include <iostream>
using namespace std;

const int CAPACITY = 100;

class Stack {
private:
    int data[CAPACITY];
    int topIndex;

public:
    Stack() { topIndex = -1; }

    bool isEmpty() const { return topIndex == -1; }
    bool isFull()  const { return topIndex == CAPACITY - 1; }
    int  size()    const { return topIndex + 1; }

    void push(int value) {
        if (isFull()) { cout << "Stack overflow on " << value << endl; return; }
        data[++topIndex] = value;
    }

    int pop() {
        if (isEmpty()) { cout << "Stack underflow" << endl; return -1; }
        return data[topIndex--];
    }

    int peek() const {
        if (isEmpty()) { cout << "Stack is empty" << endl; return -1; }
        return data[topIndex];
    }

    void display() const {                 // top first
        cout << "top -> ";
        for (int i = topIndex; i >= 0; i--) cout << data[i] << " ";
        cout << endl;
    }
};

bool isBalanced(const string& text) {      // classic stack use case
    Stack brackets;
    for (int i = 0; i < (int)text.size(); i++) {
        char c = text[i];
        if (c == '(' || c == '[' || c == '{') brackets.push(c);
        else if (c == ')' || c == ']' || c == '}') {
            if (brackets.isEmpty()) return false;
            char open = (char)brackets.pop();
            if ((c == ')' && open != '(') || (c == ']' && open != '[') ||
                (c == '}' && open != '{')) return false;
        }
    }
    return brackets.isEmpty();
}

int main() {
    Stack stack;

    stack.push(10);
    stack.push(20);
    stack.push(30);
    cout << "after pushes    : "; stack.display();

    cout << "peek            : " << stack.peek() << endl;
    cout << "pop             : " << stack.pop() << endl;
    cout << "after pop       : "; stack.display();
    cout << "size            : " << stack.size() << endl;
    cout << "isEmpty         : " << (stack.isEmpty() ? "yes" : "no") << endl;

    stack.pop();
    stack.pop();
    stack.pop();                    // underflow message
    cout << "empty after pops: " << (stack.isEmpty() ? "yes" : "no") << endl;

    cout << "balanced {[()]} : " << (isBalanced("{[()]}") ? "yes" : "no") << endl;
    cout << "balanced {[(])} : " << (isBalanced("{[(])}") ? "yes" : "no") << endl;
    system("pause");
    return 0;
}
