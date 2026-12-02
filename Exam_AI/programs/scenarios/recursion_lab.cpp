// SCENARIO: recursion across one lab sheet
// The lab asks for recursive functions: factorial, fibonacci, gcd and the
// sum of the digits of a roll number.
#include <iostream>
using namespace std;

long long factorial(int n) {
    if (n <= 1) return 1;
    return n * factorial(n - 1);
}

int fibonacci(int n) {
    if (n <= 1) return n;
    return fibonacci(n - 1) + fibonacci(n - 2);
}

int gcd(int a, int b) {
    if (b == 0) return a;
    return gcd(b, a % b);
}

int digitSum(int number) {
    if (number == 0) return 0;
    return (number % 10) + digitSum(number / 10);
}

int main() {
    cout << "factorial of 6      : " << factorial(6) << endl;
    cout << "factorial of 10     : " << factorial(10) << endl;

    cout << "fibonacci series    : ";
    for (int i = 0; i < 10; i++) cout << fibonacci(i) << " ";
    cout << endl;

    cout << "gcd of 84 and 36    : " << gcd(84, 36) << endl;
    cout << "digit sum of 2023-  : " << digitSum(2023845) << endl;

    system("pause");
    return 0;
}
