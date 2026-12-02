// KEYWORDS: min heap monitor reading lowest vital smallest
// Lowest reading first monitor
// Scenario: Lowest reading first monitor. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

const int CAPACITY = 12;

class VitalHeap {
private:
    int heap[CAPACITY];
    int count;

    void swapValues(int first, int second) {
        int hold = heap[first];
        heap[first] = heap[second];
        heap[second] = hold;
    }

    void siftUp(int index) {
        // Parent of index is (index - 1) / 2; swap while the child is bigger.
        while (index > 0) {
            int parent = (index - 1) / 2;
            if (heap[index] >= heap[parent]) {
                return;
            }
            swapValues(index, parent);
            index = parent;
        }
    }

    void siftDown(int index) {
        while (true) {
            int smallest = index;
            int left = 2 * index + 1;
            int right = 2 * index + 2;
            if (left < count && heap[left] < heap[smallest]) {
                smallest = left;
            }
            if (right < count && heap[right] < heap[smallest]) {
                smallest = right;
            }
            if (smallest == index) {
                return;
            }
            swapValues(index, smallest);
            index = smallest;
        }
    }

public:
    VitalHeap() {
        // A min heap keeps the smallest value at index 0, ready in O(1).
        count = 0;
    }

    bool isEmpty() {
        return count == 0;
    }

    bool isFull() {
        return count == CAPACITY;
    }

    void insert(int value) {
        if (isFull()) {
            cout << "Heap Overflow: cannot insert " << value << ", the heap is full" << endl;
            return;
        }
        heap[count] = value;
        count++;
        siftUp(count - 1);
    }

    int peek() {
        if (isEmpty()) {
            cout << "Heap is empty, nothing at the top" << endl;
            return 0;
        }
        return heap[0];
    }

    int extractTop() {
        if (isEmpty()) {
            cout << "Heap Underflow: nothing to remove" << endl;
            return 0;
        }
        int top = heap[0];
        count--;
        heap[0] = heap[count];
        if (count > 0) {
            siftDown(0);
        }
        return top;
    }

    void buildHeap(int values[], int size) {
        // Bottom up build: only the internal nodes need sifting.
        if (size > CAPACITY) {
            cout << "Heap Overflow: " << size << " values do not fit" << endl;
            return;
        }
        for (int i = 0; i < size; i++) {
            heap[i] = values[i];
        }
        count = size;
        for (int i = count / 2 - 1; i >= 0; i--) {
            siftDown(i);
        }
    }

    void heapifyAt(int index) {
        if (index < 0 || index >= count) {
            cout << "Index out of range for heapify" << endl;
            return;
        }
        siftDown(index);
    }

    void heapSort() {
        // Repeatedly move the top to the end; the array ends up ascending.
        int saved = count;
        while (count > 1) {
            swapValues(0, count - 1);
            count--;
            siftDown(0);
        }
        count = saved;
        cout << "Heap sort descending: ";
        for (int i = 0; i < count; i++) {
            cout << heap[i] << " ";
        }
        cout << endl;
    }

    void display() {
        if (isEmpty()) {
            cout << "Heap is empty" << endl;
            return;
        }
        cout << "Heap array: ";
        for (int i = 0; i < count; i++) {
            cout << heap[i] << " ";
        }
        cout << endl;
    }
};

int main() {
    VitalHeap heap;

    heap.insert(96);
    heap.insert(88);
    heap.insert(102);
    heap.insert(91);
    heap.display();
    cout << "Top: " << heap.peek() << endl;
    cout << "Extracted: " << heap.extractTop() << endl;
    heap.display();

    int values[6] = { 12, 5, 30, 8, 21, 3 };
    heap.buildHeap(values, 6);
    heap.display();
    heap.heapifyAt(1);
    heap.heapSort();

    heap.heapifyAt(99);
    while (!heap.isEmpty()) {
        heap.extractTop();
    }
    heap.extractTop();

    system("pause");
    return 0;
}
