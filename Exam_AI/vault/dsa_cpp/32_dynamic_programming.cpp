// KEYWORDS: dynamic programming fibonacci longest common subsequence knapsack edit distance coin change lcs memoization tabulation
#include <iostream>
#include <string>

const int MAX_N = 50;

long long fibonacciIterative(int n) {
    if (n <= 1) {
        return n;
    }
    long long previous = 0;
    long long current = 1;
    for (int i = 2; i <= n; i++) {
        long long next = previous + current;
        previous = current;
        current = next;
    }
    return current;
}

long long fibonacciMemo(int n, long long memo[]) {
    if (n <= 1) {
        return n;
    }
    if (memo[n] != -1) {
        return memo[n];
    }
    memo[n] = fibonacciMemo(n - 1, memo) + fibonacciMemo(n - 2, memo);
    return memo[n];
}

int longestCommonSubsequence(const std::string& first, const std::string& second) {
    int table[MAX_N][MAX_N];
    int rows = (int)first.length();
    int columns = (int)second.length();

    for (int i = 0; i <= rows; i++) {
        for (int j = 0; j <= columns; j++) {
            if (i == 0 || j == 0) {
                table[i][j] = 0;
            } else if (first[i - 1] == second[j - 1]) {
                table[i][j] = table[i - 1][j - 1] + 1;
            } else {
                table[i][j] = (table[i - 1][j] > table[i][j - 1])
                                  ? table[i - 1][j]
                                  : table[i][j - 1];
            }
        }
    }
    return table[rows][columns];
}

std::string longestCommonSubsequenceText(const std::string& first,
                                         const std::string& second) {
    int table[MAX_N][MAX_N];
    int rows = (int)first.length();
    int columns = (int)second.length();

    for (int i = 0; i <= rows; i++) {
        for (int j = 0; j <= columns; j++) {
            if (i == 0 || j == 0) {
                table[i][j] = 0;
            } else if (first[i - 1] == second[j - 1]) {
                table[i][j] = table[i - 1][j - 1] + 1;
            } else {
                table[i][j] = (table[i - 1][j] > table[i][j - 1])
                                  ? table[i - 1][j]
                                  : table[i][j - 1];
            }
        }
    }

    std::string result = "";
    int i = rows;
    int j = columns;
    while (i > 0 && j > 0) {
        if (first[i - 1] == second[j - 1]) {
            result = first[i - 1] + result;
            i--;
            j--;
        } else if (table[i - 1][j] >= table[i][j - 1]) {
            i--;
        } else {
            j--;
        }
    }
    return result;
}

int knapsack(int weights[], int values[], int items, int capacity) {
    int table[MAX_N][MAX_N];
    for (int i = 0; i <= items; i++) {
        for (int w = 0; w <= capacity; w++) {
            if (i == 0 || w == 0) {
                table[i][w] = 0;
            } else if (weights[i - 1] <= w) {
                int withItem = values[i - 1] + table[i - 1][w - weights[i - 1]];
                int withoutItem = table[i - 1][w];
                table[i][w] = (withItem > withoutItem) ? withItem : withoutItem;
            } else {
                table[i][w] = table[i - 1][w];
            }
        }
    }
    return table[items][capacity];
}

int editDistance(const std::string& first, const std::string& second) {
    int table[MAX_N][MAX_N];
    int rows = (int)first.length();
    int columns = (int)second.length();

    for (int i = 0; i <= rows; i++) {
        for (int j = 0; j <= columns; j++) {
            if (i == 0) {
                table[i][j] = j;
            } else if (j == 0) {
                table[i][j] = i;
            } else if (first[i - 1] == second[j - 1]) {
                table[i][j] = table[i - 1][j - 1];
            } else {
                int smallest = table[i - 1][j - 1];
                if (table[i - 1][j] < smallest) {
                    smallest = table[i - 1][j];
                }
                if (table[i][j - 1] < smallest) {
                    smallest = table[i][j - 1];
                }
                table[i][j] = smallest + 1;
            }
        }
    }
    return table[rows][columns];
}

int coinChange(int coins[], int coinCount, int amount) {
    int table[MAX_N];
    table[0] = 0;
    for (int value = 1; value <= amount; value++) {
        table[value] = 1000000;
    }
    for (int value = 1; value <= amount; value++) {
        for (int i = 0; i < coinCount; i++) {
            if (coins[i] <= value) {
                int candidate = table[value - coins[i]] + 1;
                if (candidate < table[value]) {
                    table[value] = candidate;
                }
            }
        }
    }
    return (table[amount] == 1000000) ? -1 : table[amount];
}

int main() {
    long long memo[MAX_N];
    for (int i = 0; i < MAX_N; i++) {
        memo[i] = -1;
    }
    std::cout << "Fibonacci 10 iterative : " << fibonacciIterative(10) << std::endl;
    std::cout << "Fibonacci 20 iterative : " << fibonacciIterative(20) << std::endl;
    std::cout << "Fibonacci 15 memoized  : " << fibonacciMemo(15, memo) << std::endl;

    std::string first = "AGGTAB";
    std::string second = "GXTXAYB";
    std::cout << std::endl;
    std::cout << "LCS length of " << first << " and " << second << " : "
              << longestCommonSubsequence(first, second) << std::endl;
    std::cout << "LCS text : "
              << longestCommonSubsequenceText(first, second) << std::endl;

    int weights[4] = {1, 3, 4, 5};
    int values[4] = {1, 4, 5, 7};
    std::cout << std::endl;
    std::cout << "0/1 knapsack with capacity 7 : "
              << knapsack(weights, values, 4, 7) << std::endl;

    std::cout << "Edit distance kitten -> sitting : "
              << editDistance("kitten", "sitting") << std::endl;
    std::cout << "Edit distance book -> back : "
              << editDistance("book", "back") << std::endl;

    int coins[3] = {1, 5, 6};
    std::cout << std::endl;
    std::cout << "Minimum coins for 11 from {1,5,6} : "
              << coinChange(coins, 3, 11) << std::endl;
    std::cout << "Minimum coins for 9  from {1,5,6} : "
              << coinChange(coins, 3, 9) << std::endl;

    system("pause");
    return 0;
}
