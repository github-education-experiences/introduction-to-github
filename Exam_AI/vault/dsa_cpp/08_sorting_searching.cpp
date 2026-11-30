// KEYWORDS: merge sort quick sort binary search recursion divide and conquer array sorting
#include <iostream>
#include <string>

void printArray(const int data[], int length) {
    for (int i = 0; i < length; i++) {
        std::cout << data[i] << " ";
    }
    std::cout << std::endl;
}

void mergeArrays(int data[], int left, int middle, int right) {
    int leftSize = middle - left + 1;
    int rightSize = right - middle;
    int* leftPart = new int[leftSize];
    int* rightPart = new int[rightSize];
    for (int i = 0; i < leftSize; i++) {
        leftPart[i] = data[left + i];
    }
    for (int j = 0; j < rightSize; j++) {
        rightPart[j] = data[middle + 1 + j];
    }
    int i = 0;
    int j = 0;
    int k = left;
    while (i < leftSize && j < rightSize) {
        if (leftPart[i] <= rightPart[j]) {
            data[k] = leftPart[i];
            i++;
        } else {
            data[k] = rightPart[j];
            j++;
        }
        k++;
    }
    while (i < leftSize) {
        data[k] = leftPart[i];
        i++;
        k++;
    }
    while (j < rightSize) {
        data[k] = rightPart[j];
        j++;
        k++;
    }
    delete[] leftPart;
    delete[] rightPart;
}

void mergeSort(int data[], int left, int right) {
    if (left >= right) {
        return;
    }
    int middle = left + (right - left) / 2;
    mergeSort(data, left, middle);
    mergeSort(data, middle + 1, right);
    mergeArrays(data, left, middle, right);
}

void swapValues(int& a, int& b) {
    int temp = a;
    a = b;
    b = temp;
}

int partition(int data[], int low, int high) {
    int pivot = data[high];
    int smaller = low - 1;
    for (int i = low; i < high; i++) {
        if (data[i] <= pivot) {
            smaller++;
            swapValues(data[smaller], data[i]);
        }
    }
    swapValues(data[smaller + 1], data[high]);
    return smaller + 1;
}

void quickSort(int data[], int low, int high) {
    if (low >= high) {
        return;
    }
    int pivotIndex = partition(data, low, high);
    quickSort(data, low, pivotIndex - 1);
    quickSort(data, pivotIndex + 1, high);
}

int binarySearchIterative(const int data[], int length, int target) {
    int low = 0;
    int high = length - 1;
    while (low <= high) {
        int middle = low + (high - low) / 2;
        if (data[middle] == target) {
            return middle;
        }
        if (data[middle] < target) {
            low = middle + 1;
        } else {
            high = middle - 1;
        }
    }
    return -1;
}

int binarySearchRecursive(const int data[], int low, int high, int target) {
    if (low > high) {
        return -1;
    }
    int middle = low + (high - low) / 2;
    if (data[middle] == target) {
        return middle;
    }
    if (data[middle] < target) {
        return binarySearchRecursive(data, middle + 1, high, target);
    }
    return binarySearchRecursive(data, low, middle - 1, target);
}

int main() {
    int original[10] = {38, 27, 43, 3, 9, 82, 10, 55, 1, 67};
    int length = 10;

    int forMerge[10];
    for (int i = 0; i < length; i++) {
        forMerge[i] = original[i];
    }
    std::cout << "Original:  ";
    printArray(original, length);
    mergeSort(forMerge, 0, length - 1);
    std::cout << "Merge sort: ";
    printArray(forMerge, length);

    int forQuick[10];
    for (int i = 0; i < length; i++) {
        forQuick[i] = original[i];
    }
    quickSort(forQuick, 0, length - 1);
    std::cout << "Quick sort: ";
    printArray(forQuick, length);

    int targets[3] = {9, 38, 100};
    for (int i = 0; i < 3; i++) {
        int position = binarySearchIterative(forMerge, length, targets[i]);
        std::cout << "Iterative search " << targets[i] << " -> index " << position << std::endl;
    }
    for (int i = 0; i < 3; i++) {
        int position = binarySearchRecursive(forMerge, 0, length - 1, targets[i]);
        std::cout << "Recursive search " << targets[i] << " -> index " << position << std::endl;
    }

    system("pause");
    return 0;
}
