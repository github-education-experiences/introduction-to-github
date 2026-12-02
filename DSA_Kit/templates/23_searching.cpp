// TEMPLATE: linear search and binary search (iterative and recursive)
// Keywords: searching, search, linear search, binary search, sequential, sorted array
// No scenario: the class keeps the array, every search method is written once.
#include <iostream>
using namespace std;

const int CAPACITY = 20;

class SearchLab {
private:
    int data[CAPACITY];
    int count;

    int binaryRecursive(int low, int high, int key) const {
        if (low > high) return -1;
        int middle = low + (high - low) / 2;
        if (data[middle] == key) return middle;
        if (data[middle] < key) return binaryRecursive(middle + 1, high, key);
        return binaryRecursive(low, middle - 1, key);
    }

public:
    SearchLab() { count = 0; }

    bool isEmpty() const { return count == 0; }
    bool isFull()  const { return count >= CAPACITY; }
    int  size()    const { return count; }

    void load(int values[], int total) {
        count = 0;
        for (int i = 0; i < total; i++) {
            if (isFull()) { cout << "Array is full, " << values[i] << " rejected" << endl; break; }
            data[count++] = values[i];
        }
    }

    void sort() {                              // binary search needs sorted data
        for (int i = 1; i < count; i++) {
            int key = data[i], j = i - 1;
            while (j >= 0 && data[j] > key) { data[j + 1] = data[j]; j--; }
            data[j + 1] = key;
        }
    }

    int linearSearch(int key) const {
        for (int i = 0; i < count; i++) if (data[i] == key) return i;
        return -1;
    }

    int binarySearch(int key) const {
        int low = 0, high = count - 1;
        while (low <= high) {
            int middle = low + (high - low) / 2;
            if (data[middle] == key) return middle;
            if (data[middle] < key) low = middle + 1;
            else high = middle - 1;
        }
        return -1;
    }

    int binarySearchRecursive(int key) const { return binaryRecursive(0, count - 1, key); }

    int firstOccurrence(int key) const {
        int low = 0, high = count - 1, answer = -1;
        while (low <= high) {
            int middle = low + (high - low) / 2;
            if (data[middle] == key) { answer = middle; high = middle - 1; }
            else if (data[middle] < key) low = middle + 1;
            else high = middle - 1;
        }
        return answer;
    }

    void report(const char* label, int key, int index) const {
        if (index == -1) cout << label << key << " : not found" << endl;
        else cout << label << key << " : index " << index << endl;
    }

    void display(const char* label) const {
        cout << label << " : ";
        if (isEmpty()) { cout << "(empty)" << endl; return; }
        for (int i = 0; i < count; i++) cout << data[i] << " ";
        cout << endl;
    }
};

int main() {
    int unsorted[8] = {23, 5, 91, 12, 47, 8, 33, 60};
    int sorted[9] = {5, 8, 12, 12, 23, 33, 47, 60, 91};
    SearchLab lab;

    lab.load(unsorted, 8);
    lab.display("unsorted");
    lab.report("linear ", 47, lab.linearSearch(47));
    lab.report("linear ", 99, lab.linearSearch(99));

    lab.load(sorted, 9);
    lab.display("sorted  ");
    lab.report("binary iter", 47, lab.binarySearch(47));
    lab.report("binary iter", 60, lab.binarySearch(60));
    lab.report("binary iter", 4,  lab.binarySearch(4));
    lab.report("binary rec ", 91, lab.binarySearchRecursive(91));
    lab.report("binary rec ", 7,  lab.binarySearchRecursive(7));
    lab.report("first of 12", 12, lab.firstOccurrence(12));

    SearchLab blank;
    blank.display("empty lab");
    blank.report("linear ", 5, blank.linearSearch(5));

    system("pause");
    return 0;
}
