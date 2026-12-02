// KEYWORDS: heap sort heapsort delivery time ascending order array sift down bottom up
// Delivery times sorted by heap sort
// Scenario: Delivery times sorted by heap sort. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
using namespace std;

const int SIZE = 12;

class TimeSorter {
private:
    int data[SIZE];
    int count;

    void swapValues(int first, int second) {
        int hold = data[first];
        data[first] = data[second];
        data[second] = hold;
    }

    void siftDown(int index, int last) {
        // A max heap keeps the biggest value at the parent, so the sort ends ascending.
        while (true) {
            int largest = index;
            int left = 2 * index + 1;
            int right = 2 * index + 2;
            if (left <= last && data[left] > data[largest]) {
                largest = left;
            }
            if (right <= last && data[right] > data[largest]) {
                largest = right;
            }
            if (largest == index) {
                return;
            }
            swapValues(index, largest);
            index = largest;
        }
    }

public:
    TimeSorter() {
        // Nothing stored yet; the array is filled by insert().
        count = 0;
    }

    bool isEmpty() {
        return count == 0;
    }

    bool isFull() {
        return count == SIZE;
    }

    void insert(int value) {
        if (isFull()) {
            cout << "Array is full: cannot insert " << value << endl;
            return;
        }
        data[count] = value;
        count++;
    }

    void sort() {
        if (isEmpty()) {
            cout << "Nothing to sort: the array is empty" << endl;
            return;
        }
        // Phase 1: turn the whole array into a max heap, bottom up.
        for (int i = count / 2 - 1; i >= 0; i--) {
            siftDown(i, count - 1);
        }
        // Phase 2: the root is the biggest, swap it to the end and shrink the heap.
        for (int last = count - 1; last > 0; last--) {
            swapValues(0, last);
            siftDown(0, last - 1);
        }
    }

    void display() {
        if (isEmpty()) {
            cout << "The array is empty" << endl;
            return;
        }
        for (int i = 0; i < count; i++) {
            cout << data[i] << " ";
        }
        cout << endl;
    }

    int valueAt(int index) {
        if (index < 0 || index >= count) {
            cout << "Index out of range: " << index << endl;
            return data[0];
        }
        return data[index];
    }
};

int main() {
    TimeSorter list;

    list.insert(40);
    list.insert(15);
    list.insert(55);
    list.insert(25);
    list.insert(12);
    list.insert(5);

    cout << "Before sorting: ";
    list.display();

    list.sort();

    cout << "After heap sort: ";
    list.display();
    cout << "Smallest value: " << list.valueAt(0) << endl;
    cout << "Largest value: " << list.valueAt(5) << endl;

    list.valueAt(99);

    TimeSorter emptyList;
    emptyList.sort();

    system("pause");
    return 0;
}
