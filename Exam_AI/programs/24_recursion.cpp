// TEMPLATE: the recursion exercises (factorial, fibonacci, gcd, power, sum, hanoi)
// Keywords: recursion, recursive, factorial, fibonacci, gcd, power, sum of digits, hanoi
// No scenario: each function is written twice (iterative for comparison) and tested.
#include <iostream>
using namespace std;

long long factorial(int n) {
    if (n <= 1) return 1;
    return n * factorial(n - 1);
}

long long factorialLoop(int n) {
    long long result = 1;
    for (int i = 2; i <= n; i++) result *= i;
    return result;
}

long long fibonacci(int n) {
    if (n <= 1) return n;
    return fibonacci(n - 1) + fibonacci(n - 2);
}

long long fibonacciLoop(int n) {
    long long first = 0, second = 1;
    if (n == 0) return 0;
    for (int i = 2; i <= n; i++) { long long next = first + second; first = second; second = next; }
    return second;
}

int gcd(int a, int b) {
    if (b == 0) return a;
    return gcd(b, a % b);
}

long long power(int base, int exponent) {
    if (exponent == 0) return 1;
    if (exponent % 2 == 0) {
        long long half = power(base, exponent / 2);
        return half * half;
    }
    return base * power(base, exponent - 1);
}

int sumOfDigits(int n) {
    if (n == 0) return 0;
    return (n % 10) + sumOfDigits(n / 10);
}

int reverseNumber(int n, int soFar = 0) {
    if (n == 0) return soFar;
    return reverseNumber(n / 10, soFar * 10 + n % 10);
}

bool isPalindrome(const string& text, int left, int right) {
    if (left >= right) return true;
    if (text[left] != text[right]) return false;
    return isPalindrome(text, left + 1, right - 1);
}

void towerOfHanoi(int disks, char from, char helper, char to, int& moves) {
    if (disks == 0) return;
    towerOfHanoi(disks - 1, from, to, helper, moves);
    cout << "  move disk " << disks << " " << from << " -> " << to << endl;
    moves++;
    towerOfHanoi(disks - 1, helper, from, to, moves);
}

int sumArray(int data[], int n) {
    if (n == 0) return 0;
    return data[n - 1] + sumArray(data, n - 1);
}

int main() {
    cout << "factorial 0-10:" << endl;
    for (int n = 0; n <= 10; n++)
        cout << "  " << n << "! = " << factorial(n)
             << "   (loop " << factorialLoop(n) << ")" << endl;

    cout << "fibonacci 0-12 : ";
    for (int n = 0; n <= 12; n++) cout << fibonacci(n) << " ";
    cout << endl;
    cout << "fib(20) rec    : " << fibonacci(20) << " (loop " << fibonacciLoop(20) << ")" << endl;

    cout << "gcd(48, 18)    : " << gcd(48, 18) << endl;
    cout << "gcd(7, 13)     : " << gcd(7, 13) << endl;
    cout << "power(2, 10)   : " << power(2, 10) << endl;
    cout << "sum digits 4729: " << sumOfDigits(4729) << endl;
    cout << "reverse 4729   : " << reverseNumber(4729) << endl;
    cout << "palindrome madam: " << (isPalindrome("madam", 0, 4) ? "yes" : "no") << endl;
    cout << "palindrome hello: " << (isPalindrome("hello", 0, 4) ? "yes" : "no") << endl;

    int data[5] = {3, 9, 4, 7, 1};
    cout << "sum array      : " << sumArray(data, 5) << endl;

    int moves = 0;
    cout << "hanoi 3 disks:" << endl;
    towerOfHanoi(3, 'A', 'B', 'C', moves);
    cout << "total moves    : " << moves << endl;
    system("pause");
    return 0;
}
