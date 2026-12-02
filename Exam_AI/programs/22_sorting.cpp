// TEMPLATE: every sorting algorithm the lab asks for, one function each
// Keywords: sorting, sort, bubble, selection, insertion, merge, quick, heap sort, counting
// No scenario: each sort is a plain function and main() runs them on the same array.
#include <iostream>
using namespace std;

const int SIZE = 9;

void swapValues(int& a, int& b) { int hold = a; a = b; b = hold; }

void bubbleSort(int data[], int n) {
    for (int pass = 0; pass < n - 1; pass++) {
        bool swapped = false;
        for (int i = 0; i < n - 1 - pass; i++)
            if (data[i] > data[i + 1]) { swapValues(data[i], data[i + 1]); swapped = true; }
        if (!swapped) break;                 // already sorted
    }
}

void selectionSort(int data[], int n) {
    for (int i = 0; i < n - 1; i++) {
        int smallest = i;
        for (int j = i + 1; j < n; j++) if (data[j] < data[smallest]) smallest = j;
        if (smallest != i) swapValues(data[i], data[smallest]);
    }
}

void insertionSort(int data[], int n) {
    for (int i = 1; i < n; i++) {
        int key = data[i];
        int j = i - 1;
        while (j >= 0 && data[j] > key) { data[j + 1] = data[j]; j--; }
        data[j + 1] = key;
    }
}

void mergeHalves(int data[], int left, int middle, int right) {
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

void mergeSort(int data[], int left, int right) {
    if (left >= right) return;
    int middle = left + (right - left) / 2;
    mergeSort(data, left, middle);
    mergeSort(data, middle + 1, right);
    mergeHalves(data, left, middle, right);
}

int partition(int data[], int low, int high) {
    int pivot = data[high];
    int small = low - 1;
    for (int i = low; i < high; i++)
        if (data[i] < pivot) { small++; swapValues(data[small], data[i]); }
    swapValues(data[small + 1], data[high]);
    return small + 1;
}

void quickSort(int data[], int low, int high) {
    if (low >= high) return;
    int pivotIndex = partition(data, low, high);
    quickSort(data, low, pivotIndex - 1);
    quickSort(data, pivotIndex + 1, high);
}

void siftDown(int data[], int size, int index) {
    while (true) {
        int left = 2 * index + 1, right = 2 * index + 2, largest = index;
        if (left < size && data[left] > data[largest]) largest = left;
        if (right < size && data[right] > data[largest]) largest = right;
        if (largest == index) return;
        swapValues(data[index], data[largest]);
        index = largest;
    }
}

void heapSort(int data[], int n) {
    for (int i = n / 2 - 1; i >= 0; i--) siftDown(data, n, i);   // build max heap
    for (int end = n - 1; end > 0; end--) {
        swapValues(data[0], data[end]);
        siftDown(data, end, 0);
    }
}

void countingSort(int data[], int n) {
    int biggest = data[0];
    for (int i = 1; i < n; i++) if (data[i] > biggest) biggest = data[i];
    int* counts = new int[biggest + 1];
    for (int i = 0; i <= biggest; i++) counts[i] = 0;
    for (int i = 0; i < n; i++) counts[data[i]]++;
    int position = 0;
    for (int value = 0; value <= biggest; value++)
        while (counts[value]-- > 0) data[position++] = value;
    delete[] counts;
}

void print(const char* label, int data[], int n) {
    cout << label << " : ";
    for (int i = 0; i < n; i++) cout << data[i] << " ";
    cout << endl;
}

int main() {
    int original[SIZE] = {42, 7, 19, 3, 88, 56, 7, 21, 64};
    int work[SIZE];

    for (int pass = 0; pass < 9; pass++) {          // one fresh copy per algorithm
        for (int i = 0; i < SIZE; i++) work[i] = original[i];
        switch (pass) {
            case 0: bubbleSort(work, SIZE);    print("bubble   ", work, SIZE); break;
            case 1: selectionSort(work, SIZE); print("selection", work, SIZE); break;
            case 2: insertionSort(work, SIZE); print("insertion", work, SIZE); break;
            case 3: mergeSort(work, 0, SIZE - 1); print("merge   ", work, SIZE); break;
            case 4: quickSort(work, 0, SIZE - 1); print("quick   ", work, SIZE); break;
            case 5: heapSort(work, SIZE);      print("heap    ", work, SIZE); break;
            case 6: countingSort(work, SIZE);  print("counting", work, SIZE); break;
            default: break;
        }
    }
    print("original ", original, SIZE);
    system("pause");
    return 0;
}
