// KEYWORDS: lifo stack applications decimal to binary base conversion reverse string next greater element infix to prefix two stacks
#include <iostream>
#include <string>

class Stack {
private:
    int items[100];
    int topIndex;

public:
    Stack() {
        topIndex = -1;
    }

    bool isEmpty() const {
        return topIndex == -1;
    }

    bool isFull() const {
        return topIndex == 99;
    }

    void push(int value) {
        if (!isFull()) {
            topIndex++;
            items[topIndex] = value;
        }
    }

    int pop() {
        if (isEmpty()) {
            return -1;
        }
        int value = items[topIndex];
        topIndex--;
        return value;
    }

    int peek() const {
        return isEmpty() ? -1 : items[topIndex];
    }

    int size() const {
        return topIndex + 1;
    }
};

class CharStack {
private:
    char items[100];
    int topIndex;

public:
    CharStack() {
        topIndex = -1;
    }

    bool isEmpty() const {
        return topIndex == -1;
    }

    void push(char value) {
        if (topIndex < 99) {
            topIndex++;
            items[topIndex] = value;
        }
    }

    char pop() {
        if (isEmpty()) {
            return '\0';
        }
        char value = items[topIndex];
        topIndex--;
        return value;
    }

    char peek() const {
        return isEmpty() ? '\0' : items[topIndex];
    }
};

std::string decimalToBinary(int number) {
    if (number == 0) {
        return "0";
    }
    Stack stack;
    while (number > 0) {
        stack.push(number % 2);
        number = number / 2;
    }
    std::string result = "";
    while (!stack.isEmpty()) {
        result += (char)('0' + stack.pop());
    }
    return result;
}

std::string decimalToBase(int number, int base) {
    if (number == 0) {
        return "0";
    }
    Stack stack;
    while (number > 0) {
        stack.push(number % base);
        number = number / base;
    }
    std::string digits = "0123456789ABCDEF";
    std::string result = "";
    while (!stack.isEmpty()) {
        result += digits[stack.pop()];
    }
    return result;
}

std::string reverseText(const std::string& text) {
    CharStack stack;
    for (int i = 0; i < (int)text.length(); i++) {
        stack.push(text[i]);
    }
    std::string result = "";
    while (!stack.isEmpty()) {
        result += stack.pop();
    }
    return result;
}

void nextGreaterElement(int data[], int length) {
    Stack stack;
    int result[50];
    for (int i = length - 1; i >= 0; i--) {
        while (!stack.isEmpty() && stack.peek() <= data[i]) {
            stack.pop();
        }
        result[i] = stack.isEmpty() ? -1 : stack.peek();
        stack.push(data[i]);
    }
    std::cout << "Next greater element: ";
    for (int i = 0; i < length; i++) {
        std::cout << result[i] << " ";
    }
    std::cout << std::endl;
}

std::string infixToPrefix(std::string infix) {
    std::string reversed = "";
    for (int i = (int)infix.length() - 1; i >= 0; i--) {
        char ch = infix[i];
        if (ch == '(') {
            reversed += ')';
        } else if (ch == ')') {
            reversed += '(';
        } else {
            reversed += ch;
        }
    }
    CharStack stack;
    std::string postfix = "";
    for (int i = 0; i < (int)reversed.length(); i++) {
        char ch = reversed[i];
        if ((ch >= '0' && ch <= '9') || (ch >= 'a' && ch <= 'z') ||
            (ch >= 'A' && ch <= 'Z')) {
            postfix += ch;
        } else if (ch == '(') {
            stack.push(ch);
        } else if (ch == ')') {
            while (!stack.isEmpty() && stack.peek() != '(') {
                postfix += stack.pop();
            }
            stack.pop();
        } else {
            int priority = 0;
            if (ch == '^') {
                priority = 3;
            } else if (ch == '*' || ch == '/') {
                priority = 2;
            } else if (ch == '+' || ch == '-') {
                priority = 1;
            }
            while (!stack.isEmpty() && stack.peek() != '(') {
                char topChar = stack.peek();
                int topPriority = 0;
                if (topChar == '^') {
                    topPriority = 3;
                } else if (topChar == '*' || topChar == '/') {
                    topPriority = 2;
                } else if (topChar == '+' || topChar == '-') {
                    topPriority = 1;
                }
                if (topPriority > priority ||
                    (topPriority == priority && ch != '^')) {
                    postfix += stack.pop();
                } else {
                    break;
                }
            }
            stack.push(ch);
        }
    }
    while (!stack.isEmpty()) {
        postfix += stack.pop();
    }
    std::string prefix = "";
    for (int i = (int)postfix.length() - 1; i >= 0; i--) {
        prefix += postfix[i];
    }
    return prefix;
}

int main() {
    std::cout << "25 in binary     : " << decimalToBinary(25) << std::endl;
    std::cout << "255 in binary    : " << decimalToBinary(255) << std::endl;
    std::cout << "255 in hex       : " << decimalToBase(255, 16) << std::endl;
    std::cout << "100 in base 8    : " << decimalToBase(100, 8) << std::endl;
    std::cout << "Reverse of EXAM  : " << reverseText("EXAM") << std::endl;

    int data[6] = {4, 5, 2, 25, 7, 8};
    nextGreaterElement(data, 6);

    std::string infix = "(A+B)*C-D";
    std::cout << "Infix  : " << infix << std::endl;
    std::cout << "Prefix : " << infixToPrefix(infix) << std::endl;

    system("pause");
    return 0;
}
