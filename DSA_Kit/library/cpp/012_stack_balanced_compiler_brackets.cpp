// KEYWORDS: bracket parentheses validation balanced expression compiler stack
// Bracket validation in a compiler
// Scenario: Bracket validation in a compiler. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

const int CAPACITY = 20;

class BracketChecker {
private:
    char items[CAPACITY];
    int topIndex;

public:
    BracketChecker() {
        // Only opening brackets are ever pushed, so the stack stays small.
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
            cout << "Stack Overflow: the expression has too many open brackets" << endl;
            return;
        }
        topIndex++;
        items[topIndex] = value;
    }

    char pop() {
        if (isEmpty()) {
            cout << "Stack Underflow: no open bracket left" << endl;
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

    bool matches(char open, char close) {
        return (open == '(' && close == ')') || (open == '{' && close == '}')
            || (open == '[' && close == ']');
    }

    bool isBalanced(string expression) {
        while (!isEmpty()) {
            pop();
        }
        for (int i = 0; i < (int)expression.length(); i++) {
            char symbol = expression[i];
            if (symbol == '(' || symbol == '{' || symbol == '[') {
                push(symbol);
            } else if (symbol == ')' || symbol == '}' || symbol == ']') {
                if (isEmpty()) {
                    cout << "Unmatched closing bracket at position " << i << endl;
                    return false;
                }
                char open = pop();
                if (!matches(open, symbol)) {
                    cout << "Mismatched pair at position " << i << endl;
                    return false;
                }
            }
        }
        if (!isEmpty()) {
            cout << "Bracket left open at the end of the expression" << endl;
            return false;
        }
        return true;
    }
};

int main() {
    BracketChecker checker;

    string tests[4] = { "(a+b)*c", "((a+b)", "{a+[b*(c)]}", ")a+b(" };
    for (int i = 0; i < 4; i++) {
        cout << tests[i] << " -> "
             << (checker.isBalanced(tests[i]) ? "balanced" : "not balanced") << endl;
    }

    system("pause");
    return 0;
}
