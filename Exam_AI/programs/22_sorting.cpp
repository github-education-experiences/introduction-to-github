// TEMPLATE: every sorting algorithm the lab asks for, one method each
// Keywords: sorting, sort, bubble, selection, insertion, merge, quick, heap sort, counting
// No scenario: the class holds the array and every sort works on a fresh copy.
#include <iostream>
using namespace std;

const int CAPACITY = 20;

class SortingLab {
private:
    int data[CAPACITY];
    int count;

    void swapAt(int first, int second) {
        int hold = data[first]; data[first] = data[second]; data[second] = hold;
    }

    void mergeHalves(int left, int middle, int right) {
        int leftSize = middle - left + 1;
        int rightSize = right - middle;
        int* leftPart = new int[leftSize];
        int* rightPart = new int[rightSize];
        for (int i = 0; i < leftSize; i++) leftPart[i] = data[left + i];
        for (int i = 0; i < rightSize; i++) rightPart[i] = data[middle + 1 + i];

        int i = 0, j = 0, k = left;
        while (i < leftSize && j < rightSize)
            data[k++] = (leftPart[i] <= rightPart[j]) ? leftPart[i++] : rightPart[j++];
        while (i < leftSize) data[k++] = leftPart[i++];
        while (j < rightSize) data[k++] = rightPart[j++];
        delete[] leftPart;
        delete[] rightPart;
    }

    void mergeSortRange(int left, int right) {
        if (left >= right) return;
        int middle = left + (right - left) / 2;
        mergeSortRange(left, middle);
        mergeSortRange(middle + 1, right);
        mergeHalves(left, middle, right);
    }

    int partition(int low, int high) {
        int pivot = data[high];
        int small = low - 1;
        for (int i = low; i < high; i++)
            if (data[i] < pivot) { small++; swapAt(small, i); }
        swapAt(small + 1, high);
        return small + 1;
    }

    void quickSortRange(int low, int high) {
        if (low >= high) return;
        int pivotIndex = partition(low, high);
        quickSortRange(low, pivotIndex - 1);
        quickSortRange(pivotIndex + 1, high);
    }

    void siftDown(int size, int index) {
        while (true) {
            int left = 2 * index + 1, right = 2 * index + 2, largest = index;
            if (left < size && data[left] > data[largest]) largest = left;
            if (right < size && data[right] > data[largest]) largest = right;
            if (largest == index) return;
            swapAt(index, largest);
            index = largest;
        }
    }

public:
    SortingLab() { count = 0; }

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

    void bubbleSort() {
        for (int pass = 0; pass < count - 1; pass++) {
            bool swapped = false;
            for (int i = 0; i < count - 1 - pass; i++)
                if (data[i] > data[i + 1]) { swapAt(i, i + 1); swapped = true; }
            if (!swapped) break;                 // already sorted
        }
    }

    void selectionSort() {
        for (int i = 0; i < count - 1; i++) {
            int smallest = i;
            for (int j = i + 1; j < count; j++) if (data[j] < data[smallest]) smallest = j;
            if (smallest != i) swapAt(i, smallest);
        }
    }

    void insertionSort() {
        for (int i = 1; i < count; i++) {
            int key = data[i];
            int j = i - 1;
            while (j >= 0 && data[j] > key) { data[j + 1] = data[j]; j--; }
            data[j + 1] = key;
        }
    }

    void mergeSort() { mergeSortRange(0, count - 1); }
    void quickSort() { quickSortRange(0, count - 1); }

    void heapSort() {
        for (int i = count / 2 - 1; i >= 0; i--) siftDown(count, i);   // build max heap
        for (int end = count - 1; end > 0; end--) {
            swapAt(0, end);
            siftDown(end, 0);
        }
    }

    void countingSort() {
        if (isEmpty()) { cout << "Array is empty, nothing to sort" << endl; return; }
        int biggest = data[0];
        for (int i = 1; i < count; i++) if (data[i] > biggest) biggest = data[i];
        int* counts = new int[biggest + 1];
        for (int i = 0; i <= biggest; i++) counts[i] = 0;
        for (int i = 0; i < count; i++) counts[data[i]]++;
        int position = 0;
        for (int value = 0; value <= biggest; value++)
            while (counts[value]-- > 0) data[position++] = value;
        delete[] counts;
    }

    void display(const char* label) const {
        cout << label << " : ";
        if (isEmpty()) { cout << "(empty)" << endl; return; }
        for (int i = 0; i < count; i++) cout << data[i] << " ";
        cout << endl;
    }
};

int main() {
    int original[9] = {42, 7, 19, 3, 88, 56, 7, 21, 64};
    SortingLab lab;

    lab.load(original, 9); lab.bubbleSort();    lab.display("bubble   ");
    lab.load(original, 9); lab.selectionSort(); lab.display("selection");
    lab.load(original, 9); lab.insertionSort(); lab.display("insertion");
    lab.load(original, 9); lab.mergeSort();     lab.display("merge    ");
    lab.load(original, 9); lab.quickSort();     lab.display("quick    ");
    lab.load(original, 9); lab.heapSort();      lab.display("heap     ");
    lab.load(original, 9); lab.countingSort();  lab.display("counting ");

    lab.load(original, 9);
    lab.display("original ");
    cout << "size         : " << lab.size() << endl;

    SortingLab blank;
    blank.insertionSort();
    blank.display("empty lab");

    system("pause");
    return 0;
}
