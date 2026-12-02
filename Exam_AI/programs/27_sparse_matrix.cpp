// TEMPLATE: sparse matrix in triplet form (store, display, transpose, add)
// Keywords: sparse matrix, triplet, nonzero, row column value, sparse addition
// No scenario: complete class plus main() building and combining sparse matrices.
#include <iostream>
using namespace std;

const int MAX_TERMS = 50;

struct Term {
    int row;
    int column;
    int value;
};

class SparseMatrix {
private:
    Term terms[MAX_TERMS];
    int count;
    int rows;
    int columns;

public:
    SparseMatrix(int totalRows = 0, int totalColumns = 0) {
        rows = totalRows;
        columns = totalColumns;
        count = 0;
    }

    void addTerm(int row, int column, int value) {
        if (value == 0 || count >= MAX_TERMS) return;      // zeros are never stored
        terms[count].row = row;
        terms[count].column = column;
        terms[count].value = value;
        count++;
    }

    int nonzeroCount() const { return count; }

    void display() const {
        if (count == 0) { cout << "sparse matrix is empty (no non-zero term)" << endl; return; }
        cout << "rows " << rows << ", columns " << columns << ", non-zero " << count << endl;
        cout << "  row\tcol\tvalue" << endl;
        for (int i = 0; i < count; i++)
            cout << "  " << terms[i].row << "\t" << terms[i].column << "\t" << terms[i].value << endl;
    }

    int find(int row, int column) const {
        for (int i = 0; i < count; i++)
            if (terms[i].row == row && terms[i].column == column) return terms[i].value;
        return 0;                       // not found in the triplet list
    }

    SparseMatrix transpose() const {
        SparseMatrix result(columns, rows);
        for (int column = 0; column < columns; column++)
            for (int i = 0; i < count; i++)
                if (terms[i].column == column) result.addTerm(terms[i].column, terms[i].row, terms[i].value);
        return result;
    }

    SparseMatrix add(const SparseMatrix& other) const {
        SparseMatrix result(rows, columns);
        int i = 0, j = 0;
        while (i < count && j < other.count) {
            if (terms[i].row < other.terms[j].row ||
                (terms[i].row == other.terms[j].row && terms[i].column < other.terms[j].column)) {
                result.addTerm(terms[i].row, terms[i].column, terms[i].value); i++;
            } else if (terms[i].row == other.terms[j].row && terms[i].column == other.terms[j].column) {
                int sum = terms[i].value + other.terms[j].value;
                if (sum != 0) result.addTerm(terms[i].row, terms[i].column, sum);
                i++; j++;
            } else {
                result.addTerm(other.terms[j].row, other.terms[j].column, other.terms[j].value); j++;
            }
        }
        while (i < count) { result.addTerm(terms[i].row, terms[i].column, terms[i].value); i++; }
        while (j < other.count) { result.addTerm(other.terms[j].row, other.terms[j].column, other.terms[j].value); j++; }
        return result;
    }
};

int main() {
    SparseMatrix first(3, 3);
    first.addTerm(0, 0, 5);
    first.addTerm(1, 1, 8);
    first.addTerm(2, 2, 3);
    first.display();

    SparseMatrix second(3, 3);
    second.addTerm(0, 0, 2);
    second.addTerm(0, 2, 4);
    second.addTerm(1, 2, 6);
    second.display();

    cout << "sum:" << endl;
    first.add(second).display();

    cout << "value at (1,1)  : " << first.find(1, 1) << endl;
    cout << "value at (0,2)  : " << first.find(0, 2) << " (not found -> zero)" << endl;
    cout << "transpose of first:" << endl;
    first.transpose().display();
    system("pause");
    return 0;
}
