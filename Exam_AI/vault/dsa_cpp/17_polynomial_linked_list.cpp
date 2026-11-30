// KEYWORDS: polynomial linked list addition multiplication node coefficient exponent term sorted insert
#include <iostream>
#include <string>

class Term {
public:
    int coefficient;
    int exponent;
    Term* next;
    Term(int c, int e) {
        coefficient = c;
        exponent = e;
        next = NULL;
    }
};

class Polynomial {
private:
    Term* head;

    void insertSorted(int coefficient, int exponent) {
        if (coefficient == 0) {
            return;
        }
        Term* newNode = new Term(coefficient, exponent);
        if (head == NULL || head->exponent < exponent) {
            newNode->next = head;
            head = newNode;
            return;
        }
        Term* current = head;
        while (current->next != NULL && current->next->exponent > exponent) {
            current = current->next;
        }
        if (current->exponent == exponent) {
            current->coefficient += coefficient;
            delete newNode;
            return;
        }
        if (current->next != NULL && current->next->exponent == exponent) {
            current->next->coefficient += coefficient;
            delete newNode;
            return;
        }
        newNode->next = current->next;
        current->next = newNode;
    }

public:
    Polynomial() {
        head = NULL;
    }

    ~Polynomial() {
        while (head != NULL) {
            Term* target = head;
            head = head->next;
            delete target;
        }
    }

    void addTerm(int coefficient, int exponent) {
        insertSorted(coefficient, exponent);
    }

    Polynomial add(const Polynomial& other) const {
        Polynomial result;
        for (Term* current = head; current != NULL; current = current->next) {
            result.addTerm(current->coefficient, current->exponent);
        }
        for (Term* current = other.head; current != NULL; current = current->next) {
            result.addTerm(current->coefficient, current->exponent);
        }
        return result;
    }

    Polynomial multiply(const Polynomial& other) const {
        Polynomial result;
        for (Term* a = head; a != NULL; a = a->next) {
            for (Term* b = other.head; b != NULL; b = b->next) {
                result.addTerm(a->coefficient * b->coefficient,
                               a->exponent + b->exponent);
            }
        }
        return result;
    }

    long long evaluate(int x) const {
        long long total = 0;
        for (Term* current = head; current != NULL; current = current->next) {
            long long power = 1;
            for (int i = 0; i < current->exponent; i++) {
                power *= x;
            }
            total += current->coefficient * power;
        }
        return total;
    }

    void display(std::string label) const {
        std::cout << label << ": ";
        if (head == NULL) {
            std::cout << "0";
        }
        for (Term* current = head; current != NULL; current = current->next) {
            if (current != head && current->coefficient > 0) {
                std::cout << " + ";
            } else if (current != head) {
                std::cout << " - ";
            } else if (current->coefficient < 0) {
                std::cout << "-";
            }
            int value = (current->coefficient < 0) ?
                        -current->coefficient : current->coefficient;
            if (current->exponent == 0 || value != 1) {
                std::cout << value;
            }
            if (current->exponent > 1) {
                std::cout << "x^" << current->exponent;
            } else if (current->exponent == 1) {
                std::cout << "x";
            }
        }
        std::cout << std::endl;
    }
};

int main() {
    Polynomial first;
    first.addTerm(3, 4);
    first.addTerm(-2, 2);
    first.addTerm(7, 0);

    Polynomial second;
    second.addTerm(5, 3);
    second.addTerm(2, 2);
    second.addTerm(1, 0);

    first.display("P(x)");
    second.display("Q(x)");

    Polynomial sum = first.add(second);
    sum.display("P + Q");

    Polynomial product = first.multiply(second);
    product.display("P * Q");

    std::cout << "P(2) = " << first.evaluate(2) << std::endl;

    system("pause");
    return 0;
}
