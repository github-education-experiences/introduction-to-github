// KEYWORDS: array operations insert delete traverse reverse rotate second largest duplicates merge shift
#include <iostream>
#include <string>

const int CAPACITY = 100;

class Array {
private:
    int data[CAPACITY];
    int length;

public:
    Array() {
        length = 0;
    }

    void fill(int values[], int count) {
        length = 0;
        for (int i = 0; i < count && i < CAPACITY; i++) {
            data[i] = values[i];
            length++;
        }
    }

    int size() const {
        return length;
    }

    int get(int index) const {
        if (index < 0 || index >= length) {
            return -1;
        }
        return data[index];
    }

    bool insertAt(int index, int value) {
        if (index < 0 || index > length || length >= CAPACITY) {
            return false;
        }
        for (int i = length; i > index; i--) {
            data[i] = data[i - 1];
        }
        data[index] = value;
        length++;
        return true;
    }

    bool deleteAt(int index) {
        if (index < 0 || index >= length) {
            return false;
        }
        for (int i = index; i < length - 1; i++) {
            data[i] = data[i + 1];
        }
        length--;
        return true;
    }

    int linearSearch(int value) const {
        for (int i = 0; i < length; i++) {
            if (data[i] == value) {
                return i;
            }
        }
        return -1;
    }

    void reverse() {
        int left = 0;
        int right = length - 1;
        while (left < right) {
            int temp = data[left];
            data[left] = data[right];
            data[right] = temp;
            left++;
            right--;
        }
    }

    void rotateLeft(int steps) {
        if (length == 0) {
            return;
        }
        steps = steps % length;
        for (int k = 0; k < steps; k++) {
            int first = data[0];
            for (int i = 0; i < length - 1; i++) {
                data[i] = data[i + 1];
            }
            data[length - 1] = first;
        }
    }

    int secondLargest() const {
        if (length < 2) {
            return -1;
        }
        int largest = data[0];
        int second = -1;
        for (int i = 1; i < length; i++) {
            if (data[i] > largest) {
                second = largest;
                largest = data[i];
            } else if (data[i] < largest && data[i] > second) {
                second = data[i];
            }
        }
        return second;
    }

    int removeDuplicates() {
        int removed = 0;
        for (int i = 0; i < length; i++) {
            for (int j = i + 1; j < length; j++) {
                if (data[i] == data[j]) {
                    deleteAt(j);
                    removed++;
                    j--;
                }
            }
        }
        return removed;
    }

    void sortAscending() {
        for (int i = 0; i < length - 1; i++) {
            for (int j = 0; j < length - 1 - i; j++) {
                if (data[j] > data[j + 1]) {
                    int temp = data[j];
                    data[j] = data[j + 1];
                    data[j + 1] = temp;
                }
            }
        }
    }

    static Array mergeSorted(const Array& first, const Array& second) {
        Array result;
        int i = 0;
        int j = 0;
        while (i < first.length && j < second.length) {
            if (first.data[i] <= second.data[j]) {
                result.insertAt(result.length, first.data[i]);
                i++;
            } else {
                result.insertAt(result.length, second.data[j]);
                j++;
            }
        }
        while (i < first.length) {
            result.insertAt(result.length, first.data[i]);
            i++;
        }
        while (j < second.length) {
            result.insertAt(result.length, second.data[j]);
            j++;
        }
        return result;
    }

    void display(std::string label) const {
        std::cout << label << ": ";
        if (length == 0) {
            std::cout << "(empty)";
        }
        for (int i = 0; i < length; i++) {
            std::cout << data[i] << " ";
        }
        std::cout << std::endl;
    }
};

int main() {
    int values[8] = {40, 10, 30, 10, 50, 20, 30, 60};
    Array array;
    array.fill(values, 8);
    array.display("Original");

    array.insertAt(2, 99);
    array.display("After insert 99 at index 2");

    array.deleteAt(0);
    array.display("After delete index 0");

    std::cout << "Search 50 -> index " << array.linearSearch(50) << std::endl;
    std::cout << "Second largest: " << array.secondLargest() << std::endl;

    array.reverse();
    array.display("After reverse");

    array.rotateLeft(2);
    array.display("After rotate left by 2");

    array.sortAscending();
    array.display("After sort");

    std::cout << "Duplicates removed: " << array.removeDuplicates() << std::endl;
    array.display("After removing duplicates");

    int firstValues[4] = {1, 4, 7, 10};
    int secondValues[3] = {2, 5, 9};
    Array first;
    Array second;
    first.fill(firstValues, 4);
    second.fill(secondValues, 3);
    Array merged = Array::mergeSorted(first, second);
    merged.display("Merged sorted array");

    system("pause");
    return 0;
}
