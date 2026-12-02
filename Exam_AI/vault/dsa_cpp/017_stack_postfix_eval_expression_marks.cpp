// KEYWORDS: postfix evaluation stack operand operator expression result
// Expression evaluation task
// Scenario: Expression evaluation task. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

const int CAPACITY = 20;

class PostfixEvaluator {
private:
    int items[CAPACITY];
    int topIndex;

    int apply(int left, int right, char symbol) {
        if (symbol == '+') {
            return left + right;
        }
        if (symbol == '-') {
            return left - right;
        }
        if (symbol == '*') {
            return left * right;
        }
        if (symbol == '/') {
            if (right == 0) {
                cout << "Division by zero is not allowed" << endl;
                return 0;
            }
            return left / right;
        }
        return 0;
    }

public:
    PostfixEvaluator() {
        topIndex = -1;
    }

    bool isEmpty() {
        return topIndex == -1;
    }

    bool isFull() {
        return topIndex == CAPACITY - 1;
    }

    void push(int value) {
        if (isFull()) {
            cout << "Stack Overflow: the expression has too many operands" << endl;
            return;
        }
        topIndex++;
        items[topIndex] = value;
    }

    int pop() {
        if (isEmpty()) {
            cout << "Stack Underflow: not enough operands" << endl;
            return 0;
        }
        int value = items[topIndex];
        topIndex--;
        return value;
    }

    int evaluate(string postfix) {
        while (!isEmpty()) {
            pop();
        }
        for (int i = 0; i < (int)postfix.length(); i++) {
            char symbol = postfix[i];
            if (symbol == ' ') {
                continue;
            }
            if (symbol >= '0' && symbol <= '9') {
                push(symbol - '0');
            } else {
                int right = pop();
                int left = pop();
                push(apply(left, right, symbol));
            }
        }
        int result = pop();
        if (!isEmpty()) {
            cout << "Warning: operands left over, the expression is not valid" << endl;
        }
        return result;
    }
};

int main() {
    PostfixEvaluator calculator;

    string tests[4] = { "34+", "56*", "82-", "74/2+" };
    for (int i = 0; i < 4; i++) {
        cout << tests[i] << " = " << calculator.evaluate(tests[i]) << endl;
    }

    system("pause");
    return 0;
}
