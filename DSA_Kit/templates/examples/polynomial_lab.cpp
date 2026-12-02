// SCENARIO: two polynomials added for a lab question
// 4x^3 + 3x^2 + 2 and 5x^2 - 3x - 2 are added term by term using a linked list.
#include <iostream>
using namespace std;

struct Term {
    int coefficient;
    int exponent;
    Term* next;
    Term(int c, int e) : coefficient(c), exponent(e), next(NULL) {}
};

class Polynomial {
private:
    Term* head;                     // descending exponent order

public:
    Polynomial() { head = NULL; }
    ~Polynomial() { clear(); }

    void addTerm(int coefficient, int exponent) {
        if (coefficient == 0) return;
        if (head == NULL || exponent > head->exponent) {
            Term* fresh = new Term(coefficient, exponent);
            fresh->next = head;
            head = fresh;
            return;
        }
        Term* walk = head;
        while (walk->next != NULL && walk->next->exponent > exponent) walk = walk->next;
        if (walk->exponent == exponent) { walk->coefficient += coefficient; return; }
        if (walk->next != NULL && walk->next->exponent == exponent) {
            walk->next->coefficient += coefficient;
            return;
        }
        Term* fresh = new Term(coefficient, exponent);
        fresh->next = walk->next;
        walk->next = fresh;
    }

    Polynomial add(const Polynomial& other) const {
        Polynomial result;
        Term* left = head;
        Term* right = other.head;
        while (left != NULL && right != NULL) {
            if (left->exponent > right->exponent) {
                result.addTerm(left->coefficient, left->exponent); left = left->next;
            } else if (left->exponent < right->exponent) {
                result.addTerm(right->coefficient, right->exponent); right = right->next;
            } else {
                result.addTerm(left->coefficient + right->coefficient, left->exponent);
                left = left->next; right = right->next;
            }
        }
        while (left != NULL)  { result.addTerm(left->coefficient, left->exponent);  left = left->next; }
        while (right != NULL) { result.addTerm(right->coefficient, right->exponent); right = right->next; }
        return result;
    }

    int coefficientOf(int exponent) const {
        for (Term* walk = head; walk != NULL; walk = walk->next)
            if (walk->exponent == exponent) return walk->coefficient;
        return 0;                       // that power is not in the polynomial
    }

    int evaluate(int x) const {
        int total = 0;
        for (Term* walk = head; walk != NULL; walk = walk->next) {
            int power = 1;
            for (int i = 0; i < walk->exponent; i++) power *= x;
            total += walk->coefficient * power;
        }
        return total;
    }

    void display(const char* label) const {
        cout << label << " : ";
        if (head == NULL) { cout << "0 (empty polynomial)" << endl; return; }
        for (Term* walk = head; walk != NULL; walk = walk->next) {
            cout << walk->coefficient << "x^" << walk->exponent;
            if (walk->next != NULL) cout << " + ";
        }
        cout << endl;
    }

    void clear() {
        while (head != NULL) { Term* old = head; head = head->next; delete old; }
    }
};

int main() {
    Polynomial first;
    first.addTerm(4, 3);
    first.addTerm(3, 2);
    first.addTerm(2, 0);
    first.display("first ");

    Polynomial second;
    second.addTerm(5, 2);
    second.addTerm(-3, 1);
    second.addTerm(-2, 0);
    second.display("second");

    Polynomial sum = first.add(second);
    sum.display("sum   ");
    cout << "x^5 coefficient : " << sum.coefficientOf(5) << " (not found -> zero)" << endl;
    cout << "sum at x = 1  : " << sum.evaluate(1) << endl;
    cout << "first at x = 2: " << first.evaluate(2) << endl;

    system("pause");
    return 0;
}
