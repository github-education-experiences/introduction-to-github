// SCENARIO: a marks table of three students and three subjects
// The lab asks for a 2D array: total per student, class average, transpose.
#include <iostream>
using namespace std;

const int MAX_SIZE = 3;

class MarksTable {
private:
    int marks[MAX_SIZE][MAX_SIZE];      // row = student, column = subject
    int students;
    int subjects;

public:
    MarksTable(int totalStudents, int totalSubjects) {
        students = totalStudents;
        subjects = totalSubjects;
        for (int i = 0; i < MAX_SIZE; i++)
            for (int j = 0; j < MAX_SIZE; j++) marks[i][j] = 0;
    }

    bool isEmpty() const { return students == 0 || subjects == 0; }

    void fill(int table[MAX_SIZE][MAX_SIZE]) {
        for (int i = 0; i < students; i++)
            for (int j = 0; j < subjects; j++) marks[i][j] = table[i][j];
    }

    void set(int student, int subject, int mark) {
        if (student < 0 || subject < 0 || student >= students || subject >= subjects) {
            cout << "student " << student << " subject " << subject
                 << " : position not found in the table" << endl;
            return;
        }
        marks[student][subject] = mark;
    }

    int studentTotal(int student) const {
        if (student < 0 || student >= students) return 0;
        int total = 0;
        for (int j = 0; j < subjects; j++) total += marks[student][j];
        return total;
    }

    double classAverage() const {
        if (isEmpty()) { cout << "marks table is empty" << endl; return 0.0; }
        int sum = 0;
        for (int i = 0; i < students; i++)
            for (int j = 0; j < subjects; j++) sum += marks[i][j];
        return (double)sum / (students * subjects);
    }

    MarksTable transpose() const {
        MarksTable flipped(subjects, students);
        for (int i = 0; i < students; i++)
            for (int j = 0; j < subjects; j++) flipped.marks[j][i] = marks[i][j];
        return flipped;
    }

    void display(const char* label) const {
        cout << label << ":" << endl;
        if (isEmpty()) { cout << "  (empty table)" << endl; return; }
        for (int i = 0; i < students; i++) {
            cout << "  student " << i + 1 << ": ";
            for (int j = 0; j < subjects; j++) cout << marks[i][j] << "\t";
            cout << endl;
        }
    }
};

int main() {
    int table[MAX_SIZE][MAX_SIZE] = {{78, 85, 66}, {90, 72, 81}, {55, 68, 74}};
    MarksTable marks(3, 3);
    marks.fill(table);
    marks.display("marks");

    for (int i = 0; i < 3; i++)
        cout << "student " << i + 1 << " total : " << marks.studentTotal(i) << endl;
    cout << "class average        : " << marks.classAverage() << endl;

    MarksTable subjectWise = marks.transpose();
    subjectWise.display("subject wise");

    marks.set(0, 0, 80);
    marks.set(5, 5, 40);                   // guarded position
    marks.display("after correction");

    system("pause");
    return 0;
}
