// TEMPLATE: linear search and binary search (iterative and recursive)
// Keywords: searching, search, linear search, binary search, sequential, sorted array
// No scenario: every search function is here and main() tests each one.
#include <iostream>
using namespace std;

int linearSearch(int data[], int n, int key) {
    for (int i = 0; i < n; i++) if (data[i] == key) return i;
    return -1;
}

int binarySearchIterative(int data[], int n, int key) {
    int low = 0, high = n - 1;
    while (low <= high) {
        int middle = low + (high - low) / 2;
        if (data[middle] == key) return middle;
        if (data[middle] < key) low = middle + 1;
        else high = middle - 1;
    }
    return -1;
}

int binarySearchRecursive(int data[], int low, int high, int key) {
    if (low > high) return -1;
    int middle = low + (high - low) / 2;
    if (data[middle] == key) return middle;
    if (data[middle] < key) return binarySearchRecursive(data, middle + 1, high, key);
    return binarySearchRecursive(data, low, middle - 1, key);
}

int firstOccurrence(int data[], int n, int key) {
    int low = 0, high = n - 1, answer = -1;
    while (low <= high) {
        int middle = low + (high - low) / 2;
        if (data[middle] == key) { answer = middle; high = middle - 1; }
        else if (data[middle] < key) low = middle + 1;
        else high = middle - 1;
    }
    return answer;
}

void print(const char* label, int data[], int n) {
    cout << label << " : ";
    for (int i = 0; i < n; i++) cout << data[i] << " ";
    cout << endl;
}

int main() {
    int unsorted[8] = {23, 5, 91, 12, 47, 8, 33, 60};
    int sorted[9] = {5, 8, 12, 12, 23, 33, 47, 60, 91};
    print("unsorted", unsorted, 8);
    print("sorted  ", sorted, 9);

    cout << "linear 47     : index " << linearSearch(unsorted, 8, 47) << endl;
    cout << "linear 99     : index " << linearSearch(unsorted, 8, 99) << endl;

    cout << "binary it 47  : index " << binarySearchIterative(sorted, 9, 47) << endl;
    cout << "binary it 60  : index " << binarySearchIterative(sorted, 9, 60) << endl;
    cout << "binary it 4   : index " << binarySearchIterative(sorted, 9, 4) << endl;

    cout << "binary rec 91 : index " << binarySearchRecursive(sorted, 0, 8, 91) << endl;
    cout << "binary rec 7  : index " << binarySearchRecursive(sorted, 0, 8, 7) << endl;

    cout << "first 12      : index " << firstOccurrence(sorted, 9, 12) << endl;
    system("pause");
    return 0;
}
