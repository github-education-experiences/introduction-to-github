// TEMPLATE: stack using a linked list (dynamic, no fixed size)
// Keywords: stack linked list, linked stack, push pop with nodes, dynamic stack
// No scenario: every node operation is written once and main() tests all of them.
#include <iostream>
using namespace std;

struct Node {
    int data;
    Node* next;
    Node(int value) : data(value), next(NULL) {}
};

class LinkedStack {
private:
    Node* head;
    int count;

public:
    LinkedStack() { head = NULL; count = 0; }
    ~LinkedStack() { while (!isEmpty()) pop(); }

    bool isEmpty() const { return head == NULL; }
    int  size()    const { return count; }

    void push(int value) {
        Node* node = new Node(value);
        node->next = head;
        head = node;
        count++;
    }

    int pop() {
        if (isEmpty()) { cout << "Stack underflow" << endl; return -1; }
        Node* old = head;
        int value = old->data;
        head = head->next;
        delete old;
        count--;
        return value;
    }

    int peek() const {
        if (isEmpty()) { cout << "Stack is empty" << endl; return -1; }
        return head->data;
    }

    void display() const {
        cout << "top -> ";
        for (Node* walk = head; walk != NULL; walk = walk->next) cout << walk->data << " ";
        cout << endl;
    }

    void reverse() {                 // reverse the stack using the nodes only
        Node* previous = NULL;
        Node* current = head;
        while (current != NULL) {
            Node* next = current->next;
            current->next = previous;
            previous = current;
            current = next;
        }
        head = previous;
    }
};

int main() {
    LinkedStack stack;

    for (int i = 10; i <= 40; i += 10) stack.push(i);
    cout << "after pushes : "; stack.display();
    cout << "size         : " << stack.size() << endl;
    cout << "peek         : " << stack.peek() << endl;

    cout << "pop          : " << stack.pop() << endl;
    cout << "after pop    : "; stack.display();

    stack.reverse();
    cout << "after reverse: "; stack.display();

    while (!stack.isEmpty()) cout << "drained      : " << stack.pop() << endl;
    stack.pop();                     // underflow message
    system("pause");
    return 0;
}
