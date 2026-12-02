// TEMPLATE: matrix operations (add, multiply, transpose, identity, trace)
// Keywords: matrix, matrices, 2d array, addition, multiplication, transpose, identity
// No scenario: each operation is its own function and main() tests them all.
#include <iostream>
using namespace std;

const int ROWS = 3;
const int COLS = 3;

void readMatrix(int matrix[ROWS][COLS]) {
    for (int i = 0; i < ROWS; i++)
        for (int j = 0; j < COLS; j++) { cout << "row " << i << " col " << j << ": "; cin >> matrix[i][j]; }
}

void printMatrix(const char* label, int matrix[ROWS][COLS]) {
    cout << label << ":" << endl;
    for (int i = 0; i < ROWS; i++) {
        cout << "  ";
        for (int j = 0; j < COLS; j++) cout << matrix[i][j] << "\t";
        cout << endl;
    }
}

void addMatrix(int first[ROWS][COLS], int second[ROWS][COLS], int result[ROWS][COLS]) {
    for (int i = 0; i < ROWS; i++)
        for (int j = 0; j < COLS; j++) result[i][j] = first[i][j] + second[i][j];
}

void multiplyMatrix(int first[ROWS][COLS], int second[ROWS][COLS], int result[ROWS][COLS]) {
    for (int i = 0; i < ROWS; i++)
        for (int j = 0; j < COLS; j++) {
            int total = 0;
            for (int k = 0; k < COLS; k++) total += first[i][k] * second[k][j];
            result[i][j] = total;
        }
}

void transposeMatrix(int matrix[ROWS][COLS], int result[COLS][ROWS]) {
    for (int i = 0; i < ROWS; i++)
        for (int j = 0; j < COLS; j++) result[j][i] = matrix[i][j];
}

bool isIdentity(int matrix[ROWS][COLS]) {
    for (int i = 0; i < ROWS; i++)
        for (int j = 0; j < COLS; j++) {
            if (i == j && matrix[i][j] != 1) return false;
            if (i != j && matrix[i][j] != 0) return false;
        }
    return true;
}

int traceOf(int matrix[ROWS][COLS]) {
    int total = 0;
    for (int i = 0; i < ROWS; i++) total += matrix[i][i];
    return total;
}

int main() {
    int first[ROWS][COLS]  = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
    int second[ROWS][COLS] = {{9, 8, 7}, {6, 5, 4}, {3, 2, 1}};
    int result[ROWS][COLS];
    int flipped[COLS][ROWS];
    int identity[ROWS][COLS] = {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}};

    printMatrix("first", first);
    printMatrix("second", second);

    addMatrix(first, second, result);
    printMatrix("sum", result);

    multiplyMatrix(first, second, result);
    printMatrix("product", result);

    transposeMatrix(first, flipped);
    cout << "transpose of first:" << endl;
    for (int i = 0; i < COLS; i++) {
        cout << "  ";
        for (int j = 0; j < ROWS; j++) cout << flipped[i][j] << "\t";
        cout << endl;
    }

    cout << "identity check: " << (isIdentity(identity) ? "yes" : "no") << endl;
    cout << "first identity: " << (isIdentity(first) ? "yes" : "no") << endl;
    cout << "trace of first: " << traceOf(first) << endl;
    system("pause");
    return 0;
}
