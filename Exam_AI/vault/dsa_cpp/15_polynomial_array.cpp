// KEYWORDS: polynomial addition multiplication array coefficients degree evaluate derivative
#include <iostream>
#include <string>

const int MAX_DEGREE = 20;

class Polynomial {
private:
    int coefficient[MAX_DEGREE + 1];
    int degree;

public:
    Polynomial() {
        degree = 0;
        for (int i = 0; i <= MAX_DEGREE; i++) {
            coefficient[i] = 0;
        }
    }

    void setTerm(int power, int value) {
        if (power < 0 || power > MAX_DEGREE) {
            return;
        }
        coefficient[power] = value;
        if (value != 0 && power > degree) {
            degree = power;
        }
    }

    int getDegree() const {
        return degree;
    }

    int getCoefficient(int power) const {
        if (power < 0 || power > MAX_DEGREE) {
            return 0;
        }
        return coefficient[power];
    }

    Polynomial add(const Polynomial& other) const {
        Polynomial result;
        int limit = (degree > other.degree) ? degree : other.degree;
        for (int power = 0; power <= limit; power++) {
            result.setTerm(power, coefficient[power] + other.coefficient[power]);
        }
        return result;
    }

    Polynomial multiply(const Polynomial& other) const {
        Polynomial result;
        for (int i = 0; i <= degree; i++) {
            for (int j = 0; j <= other.degree; j++) {
                if (i + j <= MAX_DEGREE) {
                    int value = result.getCoefficient(i + j) +
                                coefficient[i] * other.coefficient[j];
                    result.setTerm(i + j, value);
                }
            }
        }
        return result;
    }

    Polynomial derivative() const {
        Polynomial result;
        for (int power = 1; power <= degree; power++) {
            result.setTerm(power - 1, coefficient[power] * power);
        }
        return result;
    }

    long long evaluate(int x) const {
        long long result = 0;
        for (int power = MAX_DEGREE; power >= 0; power--) {
            result = result * x + coefficient[power];
        }
        return result;
    }

    void display(std::string label) const {
        std::cout << label << ": ";
        bool printed = false;
        for (int power = degree; power >= 0; power--) {
            if (coefficient[power] == 0) {
                continue;
            }
            if (printed && coefficient[power] > 0) {
                std::cout << " + ";
            } else if (printed) {
                std::cout << " - ";
            } else if (coefficient[power] < 0) {
                std::cout << "-";
            }
            int value = (coefficient[power] < 0) ? -coefficient[power] : coefficient[power];
            if (power == 0 || value != 1) {
                std::cout << value;
            }
            if (power > 1) {
                std::cout << "x^" << power;
            } else if (power == 1) {
                std::cout << "x";
            }
            printed = true;
        }
        if (!printed) {
            std::cout << "0";
        }
        std::cout << std::endl;
    }
};

int main() {
    Polynomial first;
    first.setTerm(2, 3);
    first.setTerm(1, 2);
    first.setTerm(0, 5);

    Polynomial second;
    second.setTerm(1, 4);
    second.setTerm(0, 1);

    first.display("P(x)");
    second.display("Q(x)");

    Polynomial sum = first.add(second);
    sum.display("P + Q");

    Polynomial product = first.multiply(second);
    product.display("P * Q");

    Polynomial derived = first.derivative();
    derived.display("P'(x)");

    std::cout << "P(2) = " << first.evaluate(2) << std::endl;
    std::cout << "Degree of P = " << first.getDegree() << std::endl;
    std::cout << "Coefficient of x^2 in P = " << first.getCoefficient(2) << std::endl;

    system("pause");
    return 0;
}
