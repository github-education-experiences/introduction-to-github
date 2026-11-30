// KEYWORDS: recursion recursive factorial fibonacci tower of hanoi gcd power sum of digits base case stack
#include <iostream>
#include <string>

long long factorial(int number) {
    if (number <= 1) {
        return 1;
    }
    return number * factorial(number - 1);
}

long long fibonacci(int position) {
    if (position <= 1) {
        return position;
    }
    return fibonacci(position - 1) + fibonacci(position - 2);
}

void towerOfHanoi(int disks, char source, char helper, char target, int& moves) {
    if (disks == 1) {
        moves++;
        std::cout << "move disk 1 from " << source << " to " << target << std::endl;
        return;
    }
    towerOfHanoi(disks - 1, source, target, helper, moves);
    moves++;
    std::cout << "move disk " << disks << " from " << source << " to " << target << std::endl;
    towerOfHanoi(disks - 1, helper, source, target, moves);
}

int gcd(int first, int second) {
    if (second == 0) {
        return first;
    }
    return gcd(second, first % second);
}

int power(int base, int exponent) {
    if (exponent == 0) {
        return 1;
    }
    return base * power(base, exponent - 1);
}

int digitSum(int number) {
    if (number == 0) {
        return 0;
    }
    return number % 10 + digitSum(number / 10);
}

void printBinary(int number) {
    if (number == 0) {
        return;
    }
    printBinary(number / 2);
    std::cout << number % 2;
}

int main() {
    std::cout << "Factorial of 6: " << factorial(6) << std::endl;
    std::cout << "Factorial of 10: " << factorial(10) << std::endl;

    std::cout << "Fibonacci series (first 10): ";
    for (int i = 0; i < 10; i++) {
        std::cout << fibonacci(i) << " ";
    }
    std::cout << std::endl;

    int moves = 0;
    std::cout << "Tower of Hanoi with 3 disks:" << std::endl;
    towerOfHanoi(3, 'A', 'B', 'C', moves);
    std::cout << "Total moves: " << moves << std::endl;

    std::cout << "GCD of 48 and 18: " << gcd(48, 18) << std::endl;
    std::cout << "2 power 10: " << power(2, 10) << std::endl;
    std::cout << "Digit sum of 9875: " << digitSum(9875) << std::endl;
    std::cout << "Binary of 25: ";
    printBinary(25);
    std::cout << std::endl;

    system("pause");
    return 0;
}
