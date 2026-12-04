// TEMPLATE: infix to postfix, postfix evaluation, balanced brackets
// Keywords: infix, postfix, prefix, expression, precedence, evaluation, brackets, stack
// No scenario: complete class plus main() converting and evaluating expressions.
#include <iostream>
#include <string>
using namespace std;

const int CAPACITY = 100;

class Expression {
private:
    static int precedence(char op) {
        if (op == '+' || op == '-') return 1;
        if (op == '*' || op == '/') return 2;
        if (op == '^') return 3;
        return 0;
    }

    static bool isOperand(char c) { return c >= '0' && c <= '9'; }

public:
    static string infixToPostfix(const string& infix) {
        char stack[CAPACITY];
        int top = -1;
        string result;
        if (infix.empty()) { cout << "expression is empty, nothing to convert" << endl; return result; }
        for (int i = 0; i < (int)infix.size(); i++) {
            char c = infix[i];
            if (c == ' ') continue;
            if (isOperand(c)) { result += c; result += ' '; }
            else if (c == '(') stack[++top] = c;
            else if (c == ')') {
                while (top >= 0 && stack[top] != '(') { result += stack[top--]; result += ' '; }
                if (top >= 0) top--;                       // remove the '('
            } else {
                while (top >= 0 && stack[top] != '(' &&
                       precedence(stack[top]) >= precedence(c)) {
                    result += stack[top--];
                    result += ' ';
                }
                stack[++top] = c;
            }
        }
        while (top >= 0) { result += stack[top--]; result += ' '; }
        return result;
    }

    static int evaluatePostfix(const string& postfix) {
        if (postfix.empty()) { cout << "postfix expression is empty : not found" << endl; return 0; }
        int stack[CAPACITY];
        int top = -1;
        for (int i = 0; i < (int)postfix.size(); i++) {
            char c = postfix[i];
            if (c == ' ') continue;
            if (isOperand(c)) { stack[++top] = c - '0'; continue; }
            int b = stack[top--];
            int a = stack[top--];
            if (c == '+') stack[++top] = a + b;
            else if (c == '-') stack[++top] = a - b;
            else if (c == '*') stack[++top] = a * b;
            else if (c == '/') stack[++top] = (b == 0) ? 0 : a / b;
            else if (c == '^') {
                int value = 1;
                for (int k = 0; k < b; k++) value *= a;
                stack[++top] = value;
            }
        }
        return stack[top];
    }

    static bool isBalanced(const string& text) {
        char stack[CAPACITY];
        int top = -1;
        for (int i = 0; i < (int)text.size(); i++) {
            char c = text[i];
            if (c == '(' || c == '[' || c == '{') stack[++top] = c;
            else if (c == ')' || c == ']' || c == '}') {
                if (top < 0) return false;
                char open = stack[top--];
                if ((c == ')' && open != '(') || (c == ']' && open != '[') ||
                    (c == '}' && open != '{')) return false;
            }
        }
        return top < 0;
    }
};

int main() {
    string infix = "(3+4)*5-6/2";
    string postfix = Expression::infixToPostfix(infix);
    cout << "infix         : " << infix << endl;
    cout << "postfix       : " << postfix << endl;
    cout << "value         : " << Expression::evaluatePostfix(postfix) << endl;

    string second = "2^3+4*2";
    string secondPostfix = Expression::infixToPostfix(second);
    cout << "infix         : " << second << endl;
    cout << "postfix       : " << secondPostfix << endl;
    cout << "value         : " << Expression::evaluatePostfix(secondPostfix) << endl;

    cout << "balanced {[()]}: " << (Expression::isBalanced("{[()]}") ? "yes" : "no") << endl;
    cout << "balanced {[(]}: " << (Expression::isBalanced("{[(]}") ? "yes" : "no") << endl;
    system("pause");
    return 0;
}
