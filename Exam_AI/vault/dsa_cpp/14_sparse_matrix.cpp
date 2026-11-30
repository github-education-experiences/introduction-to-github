// KEYWORDS: sparse matrix triplet representation transpose addition non zero elements row column value
#include <iostream>
#include <string>

const int MAX_TERMS = 100;

struct Term {
    int row;
    int column;
    int value;
};

class SparseMatrix {
private:
    Term terms[MAX_TERMS];
    int termCount;
    int rows;
    int columns;

public:
    SparseMatrix(int rowCount, int columnCount) {
        rows = rowCount;
        columns = columnCount;
        termCount = 0;
    }

    void addTerm(int row, int column, int value) {
        if (termCount >= MAX_TERMS || value == 0) {
            return;
        }
        terms[termCount].row = row;
        terms[termCount].column = column;
        terms[termCount].value = value;
        termCount++;
    }

    static SparseMatrix fromDense(int dense[4][4], int rowCount, int columnCount) {
        SparseMatrix result(rowCount, columnCount);
        for (int i = 0; i < rowCount; i++) {
            for (int j = 0; j < columnCount; j++) {
                if (dense[i][j] != 0) {
                    result.addTerm(i, j, dense[i][j]);
                }
            }
        }
        return result;
    }

    int nonZeroCount() const {
        return termCount;
    }

    SparseMatrix transpose() const {
        SparseMatrix result(columns, rows);
        for (int column = 0; column < columns; column++) {
            for (int i = 0; i < termCount; i++) {
                if (terms[i].column == column) {
                    result.addTerm(terms[i].column, terms[i].row, terms[i].value);
                }
            }
        }
        return result;
    }

    SparseMatrix add(const SparseMatrix& other) const {
        SparseMatrix result(rows, columns);
        for (int i = 0; i < termCount; i++) {
            result.addTerm(terms[i].row, terms[i].column, terms[i].value);
        }
        for (int i = 0; i < other.termCount; i++) {
            bool found = false;
            for (int j = 0; j < result.termCount; j++) {
                if (result.terms[j].row == other.terms[i].row &&
                    result.terms[j].column == other.terms[i].column) {
                    result.terms[j].value += other.terms[i].value;
                    found = true;
                    break;
                }
            }
            if (!found) {
                result.addTerm(other.terms[i].row, other.terms[i].column,
                               other.terms[i].value);
            }
        }
        return result;
    }

    void display(std::string label) const {
        std::cout << label << " (row, column, value):" << std::endl;
        for (int i = 0; i < termCount; i++) {
            std::cout << "  " << terms[i].row << ", "
                      << terms[i].column << ", "
                      << terms[i].value << std::endl;
        }
        std::cout << "Non-zero elements: " << termCount << std::endl;
    }

    void displayDense(std::string label) const {
        std::cout << label << " as matrix:" << std::endl;
        for (int i = 0; i < rows; i++) {
            for (int j = 0; j < columns; j++) {
                int value = 0;
                for (int k = 0; k < termCount; k++) {
                    if (terms[k].row == i && terms[k].column == j) {
                        value = terms[k].value;
                    }
                }
                std::cout << value << " ";
            }
            std::cout << std::endl;
        }
    }
};

int main() {
    int dense1[4][4] = {
        {0, 0, 3, 0},
        {0, 4, 0, 0},
        {0, 0, 0, 0},
        {5, 0, 0, 7}
    };
    int dense2[4][4] = {
        {0, 0, 1, 0},
        {0, 0, 0, 0},
        {2, 0, 0, 0},
        {0, 0, 0, 3}
    };

    SparseMatrix first = SparseMatrix::fromDense(dense1, 4, 4);
    SparseMatrix second = SparseMatrix::fromDense(dense2, 4, 4);

    first.display("Sparse matrix A");
    first.displayDense("A");

    SparseMatrix transposed = first.transpose();
    transposed.display("Transpose of A");
    transposed.displayDense("A transpose");

    SparseMatrix sum = first.add(second);
    sum.display("A + B");
    sum.displayDense("A + B");

    std::cout << "Saving is " << (16 - 2 * first.nonZeroCount())
              << " integer slots for A (dense has 16)." << std::endl;

    system("pause");
    return 0;
}
