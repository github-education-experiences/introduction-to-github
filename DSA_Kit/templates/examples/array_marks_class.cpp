// SCENARIO: marks of one class kept in an array
// The lab asks for an array of marks: insert, delete, total, average, topper.
#include <iostream>
using namespace std;

const int CAPACITY = 50;

class MarksList {
private:
    int marks[CAPACITY];
    int count;

public:
    MarksList() { count = 0; }

    bool isFull()  const { return count >= CAPACITY; }
    bool isEmpty() const { return count == 0; }

    void addMark(int mark) {
        if (isFull()) { cout << "Class list is full" << endl; return; }
        marks[count++] = mark;
    }

    bool removeMarkAt(int index) {
        if (index < 0 || index >= count) { cout << "No student at position " << index << endl; return false; }
        for (int i = index; i < count - 1; i++) marks[i] = marks[i + 1];
        count--;
        return true;
    }

    int searchMark(int mark) const {
        for (int i = 0; i < count; i++) if (marks[i] == mark) return i;
        return -1;
    }

    int total() const {
        int sum = 0;
        for (int i = 0; i < count; i++) sum += marks[i];
        return sum;
    }

    double average() const { return count ? (double)total() / count : 0.0; }

    int topper() const {
        if (isEmpty()) return -1;
        int best = marks[0];
        for (int i = 1; i < count; i++) if (marks[i] > best) best = marks[i];
        return best;
    }

    void display() const {
        cout << "marks: ";
        for (int i = 0; i < count; i++) cout << marks[i] << " ";
        cout << endl;
    }
};

int main() {
    MarksList classList;
    int input[6] = {72, 85, 64, 91, 58, 77};
    for (int i = 0; i < 6; i++) classList.addMark(input[i]);

    classList.display();
    cout << "total marks   : " << classList.total() << endl;
    cout << "average marks : " << classList.average() << endl;
    cout << "topper        : " << classList.topper() << endl;
    cout << "85 found at   : " << classList.searchMark(85) << endl;

    classList.removeMarkAt(2);            // student 3 left the class
    cout << "after removal : ";
    classList.display();
    cout << "average now   : " << classList.average() << endl;

    system("pause");
    return 0;
}
