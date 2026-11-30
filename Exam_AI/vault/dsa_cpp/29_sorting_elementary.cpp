// KEYWORDS: bubble sort selection sort insertion sort shell sort sorting algorithms ascending descending comparisons swaps stable
#include <iostream>
#include <string>

void swapValues(int& first, int& second) {
    int temporary = first;
    first = second;
    second = temporary;
}

void display(int data[], int size) {
    for (int i = 0; i < size; i++) {
        std::cout << data[i] << " ";
    }
    std::cout << std::endl;
}

void bubbleSort(int data[], int size, int& comparisons, int& swaps) {
    comparisons = 0;
    swaps = 0;
    for (int pass = 0; pass < size - 1; pass++) {
        bool swapped = false;
        for (int i = 0; i < size - 1 - pass; i++) {
            comparisons++;
            if (data[i] > data[i + 1]) {
                swapValues(data[i], data[i + 1]);
                swaps++;
                swapped = true;
            }
        }
        if (!swapped) {
            break;
        }
    }
}

void selectionSort(int data[], int size, int& comparisons, int& swaps) {
    comparisons = 0;
    swaps = 0;
    for (int i = 0; i < size - 1; i++) {
        int minimum = i;
        for (int j = i + 1; j < size; j++) {
            comparisons++;
            if (data[j] < data[minimum]) {
                minimum = j;
            }
        }
        if (minimum != i) {
            swapValues(data[i], data[minimum]);
            swaps++;
        }
    }
}

void insertionSort(int data[], int size, int& comparisons, int& swaps) {
    comparisons = 0;
    swaps = 0;
    for (int i = 1; i < size; i++) {
        int key = data[i];
        int j = i - 1;
        while (j >= 0) {
            comparisons++;
            if (data[j] > key) {
                data[j + 1] = data[j];
                j--;
            } else {
                break;
            }
        }
        data[j + 1] = key;
        swaps++;
    }
}

void shellSort(int data[], int size) {
    for (int gap = size / 2; gap > 0; gap = gap / 2) {
        for (int i = gap; i < size; i++) {
            int temporary = data[i];
            int j = i;
            while (j >= gap && data[j - gap] > temporary) {
                data[j] = data[j - gap];
                j = j - gap;
            }
            data[j] = temporary;
        }
        std::cout << "  gap " << gap << ": ";
        display(data, size);
    }
}

void copyArray(int source[], int destination[], int size) {
    for (int i = 0; i < size; i++) {
        destination[i] = source[i];
    }
}

int main() {
    int original[9] = {29, 10, 14, 37, 13, 5, 42, 1, 25};
    int work[9];

    std::cout << "Original      : ";
    display(original, 9);

    int comparisons = 0;
    int swaps = 0;

    copyArray(original, work, 9);
    bubbleSort(work, 9, comparisons, swaps);
    std::cout << "Bubble sort   : ";
    display(work, 9);
    std::cout << "  comparisons " << comparisons << " swaps " << swaps << std::endl;

    copyArray(original, work, 9);
    selectionSort(work, 9, comparisons, swaps);
    std::cout << "Selection sort: ";
    display(work, 9);
    std::cout << "  comparisons " << comparisons << " swaps " << swaps << std::endl;

    copyArray(original, work, 9);
    insertionSort(work, 9, comparisons, swaps);
    std::cout << "Insertion sort: ";
    display(work, 9);
    std::cout << "  comparisons " << comparisons << " shifts " << swaps << std::endl;

    copyArray(original, work, 9);
    std::cout << "Shell sort passes:" << std::endl;
    shellSort(work, 9);
    std::cout << "Shell sort    : ";
    display(work, 9);

    int nearlySorted[8] = {1, 2, 3, 5, 4, 6, 7, 8};
    bubbleSort(nearlySorted, 8, comparisons, swaps);
    std::cout << std::endl << "Nearly sorted (adaptive bubble): ";
    display(nearlySorted, 8);
    std::cout << "  comparisons " << comparisons << " swaps " << swaps << std::endl;

    system("pause");
    return 0;
}
