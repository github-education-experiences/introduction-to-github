// SCENARIO: recursion across one lab sheet
// The lab asks for recursive functions: factorial, fibonacci, gcd and the
// sum of the digits of a roll number.
#include <iostream>
using namespace std;

class LabRecursion {
private:
    int calls;

    int digitSum(int number) const {
        if (number == 0) return 0;
        return (number % 10) + digitSum(number / 10);
    }

public:
    LabRecursion() { calls = 0; }

    long long factorial(int n) {
        calls++;
        if (n < 0) { cout << "factorial of a negative number : not found" << endl; return -1; }
        if (n > 20) { cout << "factorial(" << n << ") would overflow" << endl; return -1; }
        if (n <= 1) return 1;
        return n * factorial(n - 1);
    }

    int fibonacci(int n) {
        if (n < 0) { cout << "fibonacci of a negative number : not found" << endl; return -1; }
        if (n <= 1) return n;
        return fibonacci(n - 1) + fibonacci(n - 2);
    }

    int gcd(int a, int b) const {
        if (b == 0) return a;
        return gcd(b, a % b);
    }

    int sumOfDigits(int number) const {
        if (number < 0) number = -number;
        return digitSum(number);
    }

    int countCalls() const { return calls; }
};

int main() {
    LabRecursion lab;

    cout << "factorial of 6      : " << lab.factorial(6) << endl;
    cout << "factorial of 10     : " << lab.factorial(10) << endl;
    lab.factorial(-2);                          // guarded

    cout << "fibonacci series    : ";
    for (int i = 0; i < 10; i++) cout << lab.fibonacci(i) << " ";
    cout << endl;

    cout << "gcd of 84 and 36    : " << lab.gcd(84, 36) << endl;
    cout << "digit sum of 2023845: " << lab.sumOfDigits(2023845) << endl;
    cout << "recursive calls     : " << lab.countCalls() << endl;

    system("pause");
    return 0;
}
