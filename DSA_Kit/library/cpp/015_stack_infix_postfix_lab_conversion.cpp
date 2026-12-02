// KEYWORDS: infix postfix conversion stack precedence parentheses expression
// Expression conversion lab task
// Scenario: Expression conversion lab task. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

const int CAPACITY = 20;

class PostfixConverter {
private:
    char items[CAPACITY];
    int topIndex;

    int precedence(char symbol) {
        // Multiplicative operators bind tighter than additive ones.
        if (symbol == '*' || symbol == '/') {
            return 2;
        }
        if (symbol == '+' || symbol == '-') {
            return 1;
        }
        return 0;
    }

public:
    PostfixConverter() {
        topIndex = -1;
    }

    bool isEmpty() {
        return topIndex == -1;
    }

    bool isFull() {
        return topIndex == CAPACITY - 1;
    }

    void push(char value) {
        if (isFull()) {
            cout << "Stack Overflow: expression too long for the stack" << endl;
            return;
        }
        topIndex++;
        items[topIndex] = value;
    }

    char pop() {
        if (isEmpty()) {
            cout << "Stack Underflow: no operator left" << endl;
            return '\0';
        }
        char value = items[topIndex];
        topIndex--;
        return value;
    }

    char peek() {
        if (isEmpty()) {
            return '\0';
        }
        return items[topIndex];
    }

    string toPostfix(string infix) {
        string postfix = "";
        while (!isEmpty()) {
            pop();
        }
        for (int i = 0; i < (int)infix.length(); i++) {
            char symbol = infix[i];
            if (symbol == ' ') {
                continue;
            }
            if ((symbol >= 'a' && symbol <= 'z') || (symbol >= '0' && symbol <= '9')) {
                postfix = postfix + symbol;
            } else if (symbol == '(') {
                push(symbol);
            } else if (symbol == ')') {
                while (!isEmpty() && peek() != '(') {
                    postfix = postfix + pop();
                }
                if (!isEmpty()) {
                    pop();
                }
            } else {
                // Pop every operator that binds at least as tightly.
                while (!isEmpty() && precedence(peek()) >= precedence(symbol)) {
                    postfix = postfix + pop();
                }
                push(symbol);
            }
        }
        while (!isEmpty()) {
            postfix = postfix + pop();
        }
        return postfix;
    }
};

int main() {
    PostfixConverter converter;

    string tests[4] = { "a+b", "a*b-c", "(a+b)*(c-d)", "a/b+c" };
    for (int i = 0; i < 4; i++) {
        cout << tests[i] << " -> " << converter.toPostfix(tests[i]) << endl;
    }

    system("pause");
    return 0;
}
