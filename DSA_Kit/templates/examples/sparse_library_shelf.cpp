// SCENARIO: a library shelf stored as a sparse matrix
// The shelf is 6 x 6 but only a few slots hold a book, so only the non-zero
// entries are stored (triplet form) and the shelf is reported back.
#include <iostream>
using namespace std;

const int CAPACITY = 30;

struct Entry {
    int row;
    int column;
    int bookCode;
};

class SparseShelf {
private:
    Entry entries[CAPACITY];
    int count;
    int rows;
    int columns;

public:
    SparseShelf(int totalRows, int totalColumns) {
        rows = totalRows;
        columns = totalColumns;
        count = 0;
    }

    void place(int row, int column, int bookCode) {
        if (bookCode == 0 || count >= CAPACITY) return;
        entries[count].row = row;
        entries[count].column = column;
        entries[count].bookCode = bookCode;
        count++;
    }

    int bookCount() const { return count; }

    int bookAt(int row, int column) const {
        for (int i = 0; i < count; i++)
            if (entries[i].row == row && entries[i].column == column) return entries[i].bookCode;
        return 0;                       // that slot is empty
    }

    void display() const {
        if (count == 0) { cout << "shelf is empty, no book stored" << endl; return; }
        cout << "shelf " << rows << " x " << columns
             << ", books stored " << count << endl;
        for (int i = 0; i < count; i++)
            cout << "  slot (" << entries[i].row << "," << entries[i].column
                 << ") book " << entries[i].bookCode << endl;
    }

    SparseShelf flip() const {
        SparseShelf result(columns, rows);
        for (int column = 0; column < columns; column++)
            for (int i = 0; i < count; i++)
                if (entries[i].column == column)
                    result.place(entries[i].column, entries[i].row, entries[i].bookCode);
        return result;
    }
};

int main() {
    SparseShelf shelf(6, 6);
    shelf.place(0, 1, 101);
    shelf.place(1, 4, 205);
    shelf.place(3, 2, 330);
    shelf.place(5, 5, 412);
    shelf.display();

    cout << "book at (1,4)    : " << shelf.bookAt(1, 4) << endl;
    cout << "book at (0,0)    : " << shelf.bookAt(0, 0) << " (not found -> empty slot)" << endl;
    cout << "flipped shelf:" << endl;
    shelf.flip().display();

    system("pause");
    return 0;
}
