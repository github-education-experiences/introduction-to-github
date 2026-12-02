// SCENARIO: a marks table of three students and three subjects
// The lab asks for a 2D array: total per student, class average, transpose.
#include <iostream>
using namespace std;

const int STUDENTS = 3;
const int SUBJECTS = 3;

void show(const char* label, int table[STUDENTS][SUBJECTS]) {
    cout << label << ":" << endl;
    for (int i = 0; i < STUDENTS; i++) {
        cout << "  student " << i + 1 << ": ";
        for (int j = 0; j < SUBJECTS; j++) cout << table[i][j] << "\t";
        cout << endl;
    }
}

void studentTotals(int marks[STUDENTS][SUBJECTS], int totals[STUDENTS]) {
    for (int i = 0; i < STUDENTS; i++) {
        totals[i] = 0;
        for (int j = 0; j < SUBJECTS; j++) totals[i] += marks[i][j];
    }
}

double classAverage(int marks[STUDENTS][SUBJECTS]) {
    int sum = 0;
    for (int i = 0; i < STUDENTS; i++)
        for (int j = 0; j < SUBJECTS; j++) sum += marks[i][j];
    return (double)sum / (STUDENTS * SUBJECTS);
}

void transpose(int marks[STUDENTS][SUBJECTS], int flipped[SUBJECTS][STUDENTS]) {
    for (int i = 0; i < STUDENTS; i++)
        for (int j = 0; j < SUBJECTS; j++) flipped[j][i] = marks[i][j];
}

int main() {
    int marks[STUDENTS][SUBJECTS] = {{78, 85, 66}, {90, 72, 81}, {55, 68, 74}};
    show("marks", marks);

    int totals[STUDENTS];
    studentTotals(marks, totals);
    for (int i = 0; i < STUDENTS; i++)
        cout << "student " << i + 1 << " total   : " << totals[i] << endl;

    cout << "class average       : " << classAverage(marks) << endl;

    int flipped[SUBJECTS][STUDENTS];
    transpose(marks, flipped);
    cout << "transpose (subject wise):" << endl;
    for (int i = 0; i < SUBJECTS; i++) {
        cout << "  subject " << i + 1 << ": ";
        for (int j = 0; j < STUDENTS; j++) cout << flipped[i][j] << "\t";
        cout << endl;
    }

    system("pause");
    return 0;
}
