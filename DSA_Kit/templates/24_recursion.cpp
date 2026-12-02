// TEMPLATE: the recursion exercises (factorial, fibonacci, gcd, power, hanoi)
// Keywords: recursion, recursive, factorial, fibonacci, gcd, power, sum of digits, hanoi
// No scenario: one class, one method per recursive question, every case guarded.
#include <iostream>
using namespace std;

const int CAPACITY = 8;

class RecursionLab {
private:
    int moves;                        // hanoi moves counted here

    int sumDigits(int number) const {
        if (number == 0) return 0;
        return (number % 10) + sumDigits(number / 10);
    }

    int reverseNumber(int number, int soFar) const {
        if (number == 0) return soFar;
        return reverseNumber(number / 10, soFar * 10 + number % 10);
    }

    bool palindromeCheck(const string& text, int left, int right) const {
        if (left >= right) return true;
        if (text[left] != text[right]) return false;
        return palindromeCheck(text, left + 1, right - 1);
    }

    void hanoiMove(int disks, char from, char helper, char to) {
        if (disks == 0) return;
        hanoiMove(disks - 1, from, to, helper);
        cout << "  move disk " << disks << " " << from << " -> " << to << endl;
        moves++;
        hanoiMove(disks - 1, helper, from, to);
    }

public:
    RecursionLab() { moves = 0; }

    long long factorial(int n) const {
        if (n < 0) { cout << "factorial of a negative number : not found" << endl; return -1; }
        if (n > 20) { cout << "factorial(" << n << ") would overflow a long long" << endl; return -1; }
        if (n <= 1) return 1;
        return n * factorial(n - 1);
    }

    long long fibonacci(int n) const {
        if (n < 0) { cout << "fibonacci of a negative number : not found" << endl; return -1; }
        if (n <= 1) return n;
        return fibonacci(n - 1) + fibonacci(n - 2);
    }

    int gcd(int a, int b) const {
        if (b == 0) return a;
        return gcd(b, a % b);
    }

    long long power(int base, int exponent) const {
        if (exponent < 0) { cout << "negative exponent : not found" << endl; return 0; }
        if (exponent == 0) return 1;
        if (exponent % 2 == 0) {
            long long half = power(base, exponent / 2);
            return half * half;
        }
        return base * power(base, exponent - 1);
    }

    int digitSum(int number) const {
        if (number < 0) number = -number;
        return sumDigits(number);
    }

    int reverseDigits(int number) const { return reverseNumber(number, 0); }

    bool isPalindrome(const string& text) const {
        if (text.empty()) { cout << "empty string : nothing to check" << endl; return false; }
        return palindromeCheck(text, 0, (int)text.size() - 1);
    }

    int hanoi(int disks) {
        if (disks <= 0) { cout << "hanoi with no disk : nothing to move" << endl; return 0; }
        moves = 0;
        hanoiMove(disks, 'A', 'B', 'C');
        return moves;
    }

    int sumArray(int data[], int n) const {
        if (n == 0) return 0;
        return data[n - 1] + sumArray(data, n - 1);
    }
};

int main() {
    RecursionLab lab;

    cout << "factorial 0-10:" << endl;
    for (int n = 0; n <= 10; n++) cout << "  " << n << "! = " << lab.factorial(n) << endl;
    lab.factorial(-3);                                  // guarded

    cout << "fibonacci 0-12 : ";
    for (int n = 0; n <= 12; n++) cout << lab.fibonacci(n) << " ";
    cout << endl;
    cout << "fib(20)        : " << lab.fibonacci(20) << endl;

    cout << "gcd(48, 18)    : " << lab.gcd(48, 18) << endl;
    cout << "gcd(7, 13)     : " << lab.gcd(7, 13) << endl;
    cout << "power(2, 10)   : " << lab.power(2, 10) << endl;
    cout << "sum digits 4729: " << lab.digitSum(4729) << endl;
    cout << "reverse 4729   : " << lab.reverseDigits(4729) << endl;
    cout << "palindrome madam: " << (lab.isPalindrome("madam") ? "yes" : "no") << endl;
    cout << "palindrome hello: " << (lab.isPalindrome("hello") ? "yes" : "no") << endl;
    lab.isPalindrome("");                               // guarded

    int data[CAPACITY] = {3, 9, 4, 7, 1};
    cout << "sum array      : " << lab.sumArray(data, 5) << endl;

    cout << "hanoi 3 disks:" << endl;
    cout << "total moves    : " << lab.hanoi(3) << endl;

    system("pause");
    return 0;
}
