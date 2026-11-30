// KEYWORDS: merge sort quick sort heap sort counting sort radix sort divide and conquer nlogn pivot partition stable
#include <iostream>
#include <string>

void display(int data[], int size) {
    for (int i = 0; i < size; i++) {
        std::cout << data[i] << " ";
    }
    std::cout << std::endl;
}

void copyArray(int source[], int destination[], int size) {
    for (int i = 0; i < size; i++) {
        destination[i] = source[i];
    }
}

void mergeHalves(int data[], int low, int middle, int high) {
    int leftSize = middle - low + 1;
    int rightSize = high - middle;
    int left[50];
    int right[50];

    for (int i = 0; i < leftSize; i++) {
        left[i] = data[low + i];
    }
    for (int j = 0; j < rightSize; j++) {
        right[j] = data[middle + 1 + j];
    }

    int i = 0;
    int j = 0;
    int k = low;
    while (i < leftSize && j < rightSize) {
        if (left[i] <= right[j]) {
            data[k] = left[i];
            i++;
        } else {
            data[k] = right[j];
            j++;
        }
        k++;
    }
    while (i < leftSize) {
        data[k] = left[i];
        i++;
        k++;
    }
    while (j < rightSize) {
        data[k] = right[j];
        j++;
        k++;
    }
}

void mergeSort(int data[], int low, int high) {
    if (low < high) {
        int middle = low + (high - low) / 2;
        mergeSort(data, low, middle);
        mergeSort(data, middle + 1, high);
        mergeHalves(data, low, middle, high);
    }
}

int partitionArray(int data[], int low, int high) {
    int pivot = data[high];
    int smaller = low - 1;
    for (int current = low; current < high; current++) {
        if (data[current] <= pivot) {
            smaller++;
            int temporary = data[smaller];
            data[smaller] = data[current];
            data[current] = temporary;
        }
    }
    int temporary = data[smaller + 1];
    data[smaller + 1] = data[high];
    data[high] = temporary;
    return smaller + 1;
}

void quickSort(int data[], int low, int high) {
    if (low < high) {
        int pivotIndex = partitionArray(data, low, high);
        quickSort(data, low, pivotIndex - 1);
        quickSort(data, pivotIndex + 1, high);
    }
}

void heapify(int data[], int size, int root) {
    int largest = root;
    int left = 2 * root + 1;
    int right = 2 * root + 2;

    if (left < size && data[left] > data[largest]) {
        largest = left;
    }
    if (right < size && data[right] > data[largest]) {
        largest = right;
    }
    if (largest != root) {
        int temporary = data[root];
        data[root] = data[largest];
        data[largest] = temporary;
        heapify(data, size, largest);
    }
}

void heapSort(int data[], int size) {
    for (int i = size / 2 - 1; i >= 0; i--) {
        heapify(data, size, i);
    }
    for (int i = size - 1; i > 0; i--) {
        int temporary = data[0];
        data[0] = data[i];
        data[i] = temporary;
        heapify(data, i, 0);
    }
}

void countingSort(int data[], int size, int maximumValue) {
    int counts[100];
    for (int i = 0; i <= maximumValue; i++) {
        counts[i] = 0;
    }
    for (int i = 0; i < size; i++) {
        counts[data[i]]++;
    }
    int position = 0;
    for (int value = 0; value <= maximumValue; value++) {
        while (counts[value] > 0) {
            data[position] = value;
            position++;
            counts[value]--;
        }
    }
}

void countingSortByDigit(int data[], int size, int place) {
    int output[50];
    int counts[10];
    for (int i = 0; i < 10; i++) {
        counts[i] = 0;
    }
    for (int i = 0; i < size; i++) {
        counts[(data[i] / place) % 10]++;
    }
    for (int i = 1; i < 10; i++) {
        counts[i] += counts[i - 1];
    }
    for (int i = size - 1; i >= 0; i--) {
        int digit = (data[i] / place) % 10;
        counts[digit]--;
        output[counts[digit]] = data[i];
    }
    for (int i = 0; i < size; i++) {
        data[i] = output[i];
    }
}

void radixSort(int data[], int size) {
    int maximum = data[0];
    for (int i = 1; i < size; i++) {
        if (data[i] > maximum) {
            maximum = data[i];
        }
    }
    for (int place = 1; maximum / place > 0; place = place * 10) {
        countingSortByDigit(data, size, place);
    }
}

int main() {
    int original[10] = {38, 27, 43, 3, 9, 82, 10, 55, 1, 66};
    int work[10];

    std::cout << "Original     : ";
    display(original, 10);

    copyArray(original, work, 10);
    mergeSort(work, 0, 9);
    std::cout << "Merge sort   : ";
    display(work, 10);

    copyArray(original, work, 10);
    quickSort(work, 0, 9);
    std::cout << "Quick sort   : ";
    display(work, 10);

    copyArray(original, work, 10);
    heapSort(work, 10);
    std::cout << "Heap sort    : ";
    display(work, 10);

    int small[10] = {4, 2, 2, 8, 3, 3, 1, 9, 0, 7};
    countingSort(small, 10, 9);
    std::cout << "Counting sort: ";
    display(small, 10);

    int numbers[7] = {170, 45, 75, 90, 802, 24, 2};
    radixSort(numbers, 7);
    std::cout << "Radix sort   : ";
    display(numbers, 7);

    system("pause");
    return 0;
}
