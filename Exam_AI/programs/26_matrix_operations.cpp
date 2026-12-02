// TEMPLATE: matrix operations (add, multiply, transpose, identity, trace)
// Keywords: matrix, matrices, 2d array, addition, multiplication, transpose, identity
// No scenario: one class holds the matrix and every operation is a method.
#include <iostream>
using namespace std;

const int MAX_SIZE = 3;

class MatrixLab {
private:
    int cells[MAX_SIZE][MAX_SIZE];
    int rows;
    int columns;

public:
    MatrixLab(int totalRows, int totalColumns) {
        rows = (totalRows > MAX_SIZE) ? MAX_SIZE : totalRows;
        columns = (totalColumns > MAX_SIZE) ? MAX_SIZE : totalColumns;
        for (int i = 0; i < MAX_SIZE; i++)
            for (int j = 0; j < MAX_SIZE; j++) cells[i][j] = 0;
    }

    bool isEmpty() const { return rows == 0 || columns == 0; }
    int  rowCount() const { return rows; }
    int  columnCount() const { return columns; }

    void set(int row, int column, int value) {
        if (row < 0 || column < 0 || row >= rows || column >= columns) {
            cout << "position (" << row << "," << column << ") not found in this matrix" << endl;
            return;
        }
        cells[row][column] = value;
    }

    int get(int row, int column) const {
        if (row < 0 || column < 0 || row >= rows || column >= columns) return 0;
        return cells[row][column];
    }

    void fill(int values[MAX_SIZE][MAX_SIZE]) {
        for (int i = 0; i < rows; i++)
            for (int j = 0; j < columns; j++) cells[i][j] = values[i][j];
    }

    MatrixLab add(const MatrixLab& other) const {
        MatrixLab result(rows, columns);
        for (int i = 0; i < rows; i++)
            for (int j = 0; j < columns; j++)
                result.cells[i][j] = cells[i][j] + other.cells[i][j];
        return result;
    }

    MatrixLab multiply(const MatrixLab& other) const {
        MatrixLab result(rows, other.columns);
        for (int i = 0; i < rows; i++)
            for (int j = 0; j < other.columns; j++) {
                int total = 0;
                for (int k = 0; k < columns; k++) total += cells[i][k] * other.cells[k][j];
                result.cells[i][j] = total;
            }
        return result;
    }

    MatrixLab transpose() const {
        MatrixLab result(columns, rows);
        for (int i = 0; i < rows; i++)
            for (int j = 0; j < columns; j++) result.cells[j][i] = cells[i][j];
        return result;
    }

    bool isIdentity() const {
        if (rows != columns) return false;
        for (int i = 0; i < rows; i++)
            for (int j = 0; j < columns; j++) {
                if (i == j && cells[i][j] != 1) return false;
                if (i != j && cells[i][j] != 0) return false;
            }
        return true;
    }

    int trace() const {
        if (rows != columns) { cout << "trace needs a square matrix : not found" << endl; return 0; }
        int total = 0;
        for (int i = 0; i < rows; i++) total += cells[i][i];
        return total;
    }

    void display(const char* label) const {
        cout << label << ":" << endl;
        if (isEmpty()) { cout << "  (empty matrix)" << endl; return; }
        for (int i = 0; i < rows; i++) {
            cout << "  ";
            for (int j = 0; j < columns; j++) cout << cells[i][j] << "\t";
            cout << endl;
        }
    }
};

int main() {
    int firstValues[MAX_SIZE][MAX_SIZE]  = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
    int secondValues[MAX_SIZE][MAX_SIZE] = {{9, 8, 7}, {6, 5, 4}, {3, 2, 1}};
    int identityValues[MAX_SIZE][MAX_SIZE] = {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}};

    MatrixLab first(3, 3);   first.fill(firstValues);
    MatrixLab second(3, 3);  second.fill(secondValues);
    MatrixLab identity(3, 3); identity.fill(identityValues);

    first.display("first");
    second.display("second");

    MatrixLab sum = first.add(second);
    sum.display("sum");

    MatrixLab product = first.multiply(second);
    product.display("product");

    MatrixLab flipped = first.transpose();
    flipped.display("transpose of first");

    cout << "identity check : " << (identity.isIdentity() ? "yes" : "no") << endl;
    cout << "first identity : " << (first.isIdentity() ? "yes" : "no") << endl;
    cout << "trace of first : " << first.trace() << endl;

    first.set(0, 0, 5);
    first.set(9, 9, 1);                 // guarded position
    first.display("first after set");

    MatrixLab blank(0, 0);
    blank.display("empty");

    system("pause");
    return 0;
}
