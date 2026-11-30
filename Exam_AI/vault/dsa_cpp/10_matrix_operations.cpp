// KEYWORDS: matrix addition multiplication transpose trace diagonal two dimensional array rows columns sparse
#include <iostream>
#include <string>

const int SIZE = 3;

void readMatrix(int matrix[SIZE][SIZE], std::string name) {
    std::cout << "Enter " << SIZE * SIZE << " values for matrix " << name << ":" << std::endl;
    for (int row = 0; row < SIZE; row++) {
        for (int column = 0; column < SIZE; column++) {
            std::cin >> matrix[row][column];
        }
    }
}

void printMatrix(const int matrix[SIZE][SIZE], std::string name) {
    std::cout << "Matrix " << name << ":" << std::endl;
    for (int row = 0; row < SIZE; row++) {
        for (int column = 0; column < SIZE; column++) {
            std::cout << matrix[row][column] << " ";
        }
        std::cout << std::endl;
    }
}

void addMatrices(const int first[SIZE][SIZE], const int second[SIZE][SIZE],
                 int result[SIZE][SIZE]) {
    for (int row = 0; row < SIZE; row++) {
        for (int column = 0; column < SIZE; column++) {
            result[row][column] = first[row][column] + second[row][column];
        }
    }
}

void multiplyMatrices(const int first[SIZE][SIZE], const int second[SIZE][SIZE],
                      int result[SIZE][SIZE]) {
    for (int row = 0; row < SIZE; row++) {
        for (int column = 0; column < SIZE; column++) {
            result[row][column] = 0;
            for (int inner = 0; inner < SIZE; inner++) {
                result[row][column] += first[row][inner] * second[inner][column];
            }
        }
    }
}

void transposeMatrix(const int source[SIZE][SIZE], int result[SIZE][SIZE]) {
    for (int row = 0; row < SIZE; row++) {
        for (int column = 0; column < SIZE; column++) {
            result[column][row] = source[row][column];
        }
    }
}

int traceMatrix(const int matrix[SIZE][SIZE]) {
    int total = 0;
    for (int i = 0; i < SIZE; i++) {
        total += matrix[i][i];
    }
    return total;
}

int main() {
    int first[SIZE][SIZE];
    int second[SIZE][SIZE];
    int result[SIZE][SIZE];

    readMatrix(first, "A");
    readMatrix(second, "B");
    std::cout << std::endl;

    addMatrices(first, second, result);
    printMatrix(result, "A + B");

    multiplyMatrices(first, second, result);
    printMatrix(result, "A * B");

    transposeMatrix(first, result);
    printMatrix(result, "transpose of A");

    std::cout << "Trace of A: " << traceMatrix(first) << std::endl;

    system("pause");
    return 0;
}
