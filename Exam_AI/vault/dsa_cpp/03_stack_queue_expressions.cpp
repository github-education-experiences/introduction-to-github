// KEYWORDS: stack queue circular queue infix postfix prefix balanced parentheses brackets expression evaluation lifo fifo linked stack push pop peek enqueue dequeue array stack dynamic memory
#include <iostream>
#include <string>

template <class T>
class ArrayStack {
private:
    T items[100];
    int topIndex;

public:
    ArrayStack() {
        topIndex = -1;
    }

    bool isEmpty() const {
        return topIndex == -1;
    }

    bool isFull() const {
        return topIndex == 99;
    }

    bool push(T value) {
        if (isFull()) {
            return false;
        }
        topIndex++;
        items[topIndex] = value;
        return true;
    }

    bool pop(T& value) {
        if (isEmpty()) {
            return false;
        }
        value = items[topIndex];
        topIndex--;
        return true;
    }

    T peek() const {
        if (isEmpty()) {
            return T();
        }
        return items[topIndex];
    }

    int size() const {
        return topIndex + 1;
    }
};

template <class T>
class StackNode {
public:
    T data;
    StackNode* next;
    StackNode(T value) {
        data = value;
        next = NULL;
    }
};

template <class T>
class LinkedStack {
private:
    StackNode<T>* topNode;
    int count;

public:
    LinkedStack() {
        topNode = NULL;
        count = 0;
    }

    ~LinkedStack() {
        while (topNode != NULL) {
            StackNode<T>* target = topNode;
            topNode = topNode->next;
            delete target;
        }
    }

    bool isEmpty() const {
        return topNode == NULL;
    }

    void push(T value) {
        StackNode<T>* newNode = new StackNode<T>(value);
        newNode->next = topNode;
        topNode = newNode;
        count++;
    }

    bool pop(T& value) {
        if (topNode == NULL) {
            return false;
        }
        value = topNode->data;
        StackNode<T>* target = topNode;
        topNode = topNode->next;
        delete target;
        count--;
        return true;
    }

    T peek() const {
        if (topNode == NULL) {
            return T();
        }
        return topNode->data;
    }

    int size() const {
        return count;
    }

    void display() const {
        std::cout << "Stack top -> ";
        StackNode<T>* current = topNode;
        while (current != NULL) {
            std::cout << current->data << " ";
            current = current->next;
        }
        std::cout << std::endl;
    }
};

class CircularQueue {
private:
    int items[100];
    int capacity;
    int front;
    int rear;
    int count;

public:
    CircularQueue(int cap) {
        capacity = (cap > 0 && cap <= 100) ? cap : 100;
        front = 0;
        rear = 0;
        count = 0;
    }

    bool isEmpty() const {
        return count == 0;
    }

    bool isFull() const {
        return count == capacity;
    }

    bool enqueue(int value) {
        if (isFull()) {
            std::cout << "Queue is full, cannot enqueue " << value << std::endl;
            return false;
        }
        items[rear] = value;
        rear = (rear + 1) % capacity;
        count++;
        return true;
    }

    bool dequeue(int& value) {
        if (isEmpty()) {
            return false;
        }
        value = items[front];
        front = (front + 1) % capacity;
        count--;
        return true;
    }

    int peekFront() const {
        if (isEmpty()) {
            return -1;
        }
        return items[front];
    }

    int size() const {
        return count;
    }

    void display() const {
        if (isEmpty()) {
            std::cout << "Queue is empty." << std::endl;
            return;
        }
        std::cout << "Queue front -> ";
        int index = front;
        for (int i = 0; i < count; i++) {
            std::cout << items[index] << " ";
            index = (index + 1) % capacity;
        }
        std::cout << "<- rear" << std::endl;
    }
};

bool isMatchingPair(char open, char close) {
    return (open == '(' && close == ')') ||
           (open == '[' && close == ']') ||
           (open == '{' && close == '}');
}

bool balancedBrackets(const std::string& expression) {
    ArrayStack<char> stack;
    for (int i = 0; i < (int)expression.length(); i++) {
        char ch = expression[i];
        if (ch == '(' || ch == '[' || ch == '{') {
            stack.push(ch);
        } else if (ch == ')' || ch == ']' || ch == '}') {
            if (stack.isEmpty()) {
                return false;
            }
            char open = stack.peek();
            if (!isMatchingPair(open, ch)) {
                return false;
            }
            stack.pop(open);
        }
    }
    return stack.isEmpty();
}

int precedence(char op) {
    if (op == '^') {
        return 3;
    }
    if (op == '*' || op == '/') {
        return 2;
    }
    if (op == '+' || op == '-') {
        return 1;
    }
    return 0;
}

bool isOperator(char ch) {
    return ch == '+' || ch == '-' || ch == '*' || ch == '/' || ch == '^';
}

std::string infixToPostfix(const std::string& infix) {
    ArrayStack<char> stack;
    std::string postfix = "";
    for (int i = 0; i < (int)infix.length(); i++) {
        char ch = infix[i];
        if (ch == ' ') {
            continue;
        }
        if (ch >= '0' && ch <= '9') {
            while (i < (int)infix.length() && infix[i] >= '0' && infix[i] <= '9') {
                postfix += infix[i];
                i++;
            }
            postfix += ' ';
            i--;
        } else if (ch == '(') {
            stack.push(ch);
        } else if (ch == ')') {
            char topChar = ' ';
            while (!stack.isEmpty() && stack.peek() != '(') {
                stack.pop(topChar);
                postfix += topChar;
                postfix += ' ';
            }
            if (!stack.isEmpty()) {
                stack.pop(topChar);
            }
        } else if (isOperator(ch)) {
            while (!stack.isEmpty() && stack.peek() != '(' &&
                   (precedence(stack.peek()) > precedence(ch) ||
                    (precedence(stack.peek()) == precedence(ch) && ch != '^'))) {
                char topChar = ' ';
                stack.pop(topChar);
                postfix += topChar;
                postfix += ' ';
            }
            stack.push(ch);
        }
    }
    while (!stack.isEmpty()) {
        char topChar = ' ';
        stack.pop(topChar);
        postfix += topChar;
        postfix += ' ';
    }
    return postfix;
}

int applyOperator(int left, int right, char op) {
    if (op == '+') {
        return left + right;
    }
    if (op == '-') {
        return left - right;
    }
    if (op == '*') {
        return left * right;
    }
    if (op == '/') {
        return (right == 0) ? 0 : left / right;
    }
    int result = 1;
    for (int i = 0; i < right; i++) {
        result = result * left;
    }
    return result;
}

int evaluatePostfix(const std::string& postfix) {
    ArrayStack<int> stack;
    for (int i = 0; i < (int)postfix.length(); i++) {
        char ch = postfix[i];
        if (ch == ' ') {
            continue;
        }
        if (ch >= '0' && ch <= '9') {
            int number = 0;
            while (i < (int)postfix.length() && postfix[i] >= '0' && postfix[i] <= '9') {
                number = number * 10 + (postfix[i] - '0');
                i++;
            }
            i--;
            stack.push(number);
        } else if (isOperator(ch)) {
            int right = 0;
            int left = 0;
            if (!stack.pop(right) || !stack.pop(left)) {
                std::cout << "Invalid postfix expression." << std::endl;
                return 0;
            }
            stack.push(applyOperator(left, right, ch));
        }
    }
    int result = 0;
    stack.pop(result);
    return result;
}

int main() {
    ArrayStack<int> arrayStack;
    arrayStack.push(10);
    arrayStack.push(20);
    arrayStack.push(30);
    int popped = 0;
    arrayStack.pop(popped);
    std::cout << "Array stack removed: " << popped << ", new top: " << arrayStack.peek() << std::endl;

    LinkedStack<int> linkedStack;
    linkedStack.push(1);
    linkedStack.push(2);
    linkedStack.push(3);
    linkedStack.display();
    linkedStack.pop(popped);
    std::cout << "Linked stack removed: " << popped << ", size: " << linkedStack.size() << std::endl;

    CircularQueue queue(5);
    queue.enqueue(11);
    queue.enqueue(22);
    queue.enqueue(33);
    int removed = 0;
    queue.dequeue(removed);
    queue.enqueue(44);
    std::cout << "Dequeued: " << removed << ", front is: " << queue.peekFront() << ", size: " << queue.size() << std::endl;
    queue.display();

    std::string tests[4] = {"(a+b)*(c-d)", "{[a+b]*(c)}", "(a+b]*c", "((a+b)"};
    for (int i = 0; i < 4; i++) {
        std::cout << "Balanced " << tests[i] << " ? "
                  << (balancedBrackets(tests[i]) ? "YES" : "NO") << std::endl;
    }

    std::string infix = "3 + 5 * ( 10 - 4 ) / 2 ^ 2";
    std::string postfix = infixToPostfix(infix);
    std::cout << "Infix:   " << infix << std::endl;
    std::cout << "Postfix: " << postfix << std::endl;
    std::cout << "Result:  " << evaluatePostfix(postfix) << std::endl;

    system("pause");
    return 0;
}
