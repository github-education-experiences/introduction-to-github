// KEYWORDS: linear search binary search interpolation search ternary search comparisons sorted array sequential search
#include <iostream>
#include <string>

int linearSearch(int data[], int size, int target, int& comparisons) {
    comparisons = 0;
    for (int i = 0; i < size; i++) {
        comparisons++;
        if (data[i] == target) {
            return i;
        }
    }
    return -1;
}

int binarySearch(int data[], int size, int target, int& comparisons) {
    int low = 0;
    int high = size - 1;
    comparisons = 0;
    while (low <= high) {
        int middle = low + (high - low) / 2;
        comparisons++;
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

int binarySearchRecursive(int data[], int low, int high, int target, int& comparisons) {
    if (low > high) {
        return -1;
    }
    int middle = low + (high - low) / 2;
    comparisons++;
    if (data[middle] == target) {
        return middle;
    }
    if (data[middle] < target) {
        return binarySearchRecursive(data, middle + 1, high, target, comparisons);
    }
    return binarySearchRecursive(data, low, middle - 1, target, comparisons);
}

int interpolationSearch(int data[], int size, int target, int& comparisons) {
    int low = 0;
    int high = size - 1;
    comparisons = 0;
    while (low <= high && target >= data[low] && target <= data[high]) {
        comparisons++;
        if (data[high] == data[low]) {
            if (data[low] == target) {
                return low;
            }
            break;
        }
        int position = low + (int)(((double)(high - low) /
                                    (data[high] - data[low])) *
                                   (target - data[low]));
        if (data[position] == target) {
            return position;
        }
        if (data[position] < target) {
            low = position + 1;
        } else {
            high = position - 1;
        }
    }
    return -1;
}

int countOccurrences(int data[], int size, int target) {
    int total = 0;
    for (int i = 0; i < size; i++) {
        if (data[i] == target) {
            total++;
        }
    }
    return total;
}

int firstOccurrence(int data[], int size, int target) {
    int low = 0;
    int high = size - 1;
    int answer = -1;
    while (low <= high) {
        int middle = low + (high - low) / 2;
        if (data[middle] == target) {
            answer = middle;
            high = middle - 1;
        } else if (data[middle] < target) {
            low = middle + 1;
        } else {
            high = middle - 1;
        }
    }
    return answer;
}

void displayArray(int data[], int size) {
    std::cout << "Array: ";
    for (int i = 0; i < size; i++) {
        std::cout << data[i] << " ";
    }
    std::cout << std::endl;
}

int main() {
    int data[10] = {2, 5, 8, 12, 16, 23, 38, 56, 72, 91};
    displayArray(data, 10);

    int comparisons = 0;
    int index = linearSearch(data, 10, 23, comparisons);
    std::cout << "Linear search 23    : index " << index
              << "  comparisons " << comparisons << std::endl;

    index = binarySearch(data, 10, 23, comparisons);
    std::cout << "Binary search 23    : index " << index
              << "  comparisons " << comparisons << std::endl;

    comparisons = 0;
    index = binarySearchRecursive(data, 0, 9, 56, comparisons);
    std::cout << "Recursive search 56 : index " << index
              << "  comparisons " << comparisons << std::endl;

    index = interpolationSearch(data, 10, 72, comparisons);
    std::cout << "Interpolation 72    : index " << index
              << "  comparisons " << comparisons << std::endl;

    index = binarySearch(data, 10, 100, comparisons);
    std::cout << "Binary search 100   : index " << index
              << " (not present)" << std::endl;

    int duplicates[12] = {1, 3, 3, 3, 5, 7, 7, 9, 11, 11, 11, 13};
    std::cout << std::endl;
    displayArray(duplicates, 12);
    std::cout << "Occurrences of 3    : " << countOccurrences(duplicates, 12, 3) << std::endl;
    std::cout << "Occurrences of 11   : " << countOccurrences(duplicates, 12, 11) << std::endl;
    std::cout << "First occurrence 11 : " << firstOccurrence(duplicates, 12, 11) << std::endl;

    system("pause");
    return 0;
}
