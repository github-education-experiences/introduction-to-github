// KEYWORDS: min heap max heap priority queue heapify push pop heap sort array tree
#include <iostream>
#include <string>

const int HEAP_CAPACITY = 100;

class MinHeap {
private:
    int items[HEAP_CAPACITY];
    int count;

    void swapValues(int& a, int& b) {
        int temp = a;
        a = b;
        b = temp;
    }

    void siftUp(int index) {
        while (index > 0) {
            int parent = (index - 1) / 2;
            if (items[parent] <= items[index]) {
                break;
            }
            swapValues(items[parent], items[index]);
            index = parent;
        }
    }

    void siftDown(int index) {
        while (true) {
            int left = 2 * index + 1;
            int right = 2 * index + 2;
            int smallest = index;
            if (left < count && items[left] < items[smallest]) {
                smallest = left;
            }
            if (right < count && items[right] < items[smallest]) {
                smallest = right;
            }
            if (smallest == index) {
                break;
            }
            swapValues(items[index], items[smallest]);
            index = smallest;
        }
    }

public:
    MinHeap() {
        count = 0;
    }

    bool isEmpty() const {
        return count == 0;
    }

    bool isFull() const {
        return count == HEAP_CAPACITY;
    }

    int size() const {
        return count;
    }

    int top() const {
        return (count == 0) ? -1 : items[0];
    }

    bool push(int value) {
        if (isFull()) {
            return false;
        }
        items[count] = value;
        count++;
        siftUp(count - 1);
        return true;
    }

    int pop() {
        if (count == 0) {
            return -1;
        }
        int minimum = items[0];
        count--;
        if (count > 0) {
            items[0] = items[count];
            siftDown(0);
        }
        return minimum;
    }

    void heapify(const int input[], int length) {
        count = (length > HEAP_CAPACITY) ? HEAP_CAPACITY : length;
        for (int i = 0; i < count; i++) {
            items[i] = input[i];
        }
        for (int i = count / 2 - 1; i >= 0; i--) {
            siftDown(i);
        }
    }

    void display() const {
        std::cout << "MinHeap array: ";
        for (int i = 0; i < count; i++) {
            std::cout << items[i] << " ";
        }
        std::cout << std::endl;
    }

    int heapSort(int output[]) {
        int original[HEAP_CAPACITY];
        int savedCount = count;
        for (int i = 0; i < count; i++) {
            original[i] = items[i];
        }
        int index = 0;
        while (count > 0) {
            output[index] = pop();
            index++;
        }
        for (int i = 0; i < savedCount; i++) {
            items[i] = original[i];
        }
        count = savedCount;
        return index;
    }
};

class MaxHeap {
private:
    int items[HEAP_CAPACITY];
    int count;

    void swapValues(int& a, int& b) {
        int temp = a;
        a = b;
        b = temp;
    }

    void siftUp(int index) {
        while (index > 0) {
            int parent = (index - 1) / 2;
            if (items[parent] >= items[index]) {
                break;
            }
            swapValues(items[parent], items[index]);
            index = parent;
        }
    }

    void siftDown(int index) {
        while (true) {
            int left = 2 * index + 1;
            int right = 2 * index + 2;
            int largest = index;
            if (left < count && items[left] > items[largest]) {
                largest = left;
            }
            if (right < count && items[right] > items[largest]) {
                largest = right;
            }
            if (largest == index) {
                break;
            }
            swapValues(items[index], items[largest]);
            index = largest;
        }
    }

public:
    MaxHeap() {
        count = 0;
    }

    bool isEmpty() const {
        return count == 0;
    }

    bool isFull() const {
        return count == HEAP_CAPACITY;
    }

    int size() const {
        return count;
    }

    int top() const {
        return (count == 0) ? -1 : items[0];
    }

    bool push(int value) {
        if (isFull()) {
            return false;
        }
        items[count] = value;
        count++;
        siftUp(count - 1);
        return true;
    }

    int pop() {
        if (count == 0) {
            return -1;
        }
        int maximum = items[0];
        count--;
        if (count > 0) {
            items[0] = items[count];
            siftDown(0);
        }
        return maximum;
    }

    void heapify(const int input[], int length) {
        count = (length > HEAP_CAPACITY) ? HEAP_CAPACITY : length;
        for (int i = 0; i < count; i++) {
            items[i] = input[i];
        }
        for (int i = count / 2 - 1; i >= 0; i--) {
            siftDown(i);
        }
    }

    void display() const {
        std::cout << "MaxHeap array: ";
        for (int i = 0; i < count; i++) {
            std::cout << items[i] << " ";
        }
        std::cout << std::endl;
    }

    int heapSort(int output[]) {
        int original[HEAP_CAPACITY];
        int savedCount = count;
        for (int i = 0; i < count; i++) {
            original[i] = items[i];
        }
        int index = 0;
        while (count > 0) {
            output[index] = pop();
            index++;
        }
        for (int i = 0; i < savedCount; i++) {
            items[i] = original[i];
        }
        count = savedCount;
        return index;
    }
};

int main() {
    int data[8] = {45, 12, 78, 3, 90, 34, 56, 21};

    MinHeap minHeap;
    for (int i = 0; i < 8; i++) {
        minHeap.push(data[i]);
    }
    minHeap.display();
    std::cout << "Min top: " << minHeap.top() << std::endl;
    std::cout << "Popped min: " << minHeap.pop() << std::endl;
    minHeap.display();

    int ascending[8];
    int ascendingCount = minHeap.heapSort(ascending);
    std::cout << "Heap sort ascending: ";
    for (int i = 0; i < ascendingCount; i++) {
        std::cout << ascending[i] << " ";
    }
    std::cout << std::endl;

    MaxHeap maxHeap;
    maxHeap.heapify(data, 8);
    maxHeap.display();
    std::cout << "Max top: " << maxHeap.top() << std::endl;
    std::cout << "Popped max: " << maxHeap.pop() << std::endl;

    int descending[8];
    int descendingCount = maxHeap.heapSort(descending);
    std::cout << "Heap sort descending: ";
    for (int i = 0; i < descendingCount; i++) {
        std::cout << descending[i] << " ";
    }
    std::cout << std::endl;

    system("pause");
    return 0;
}
