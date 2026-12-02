// TEMPLATE: heap as a data structure (max heap and min heap classes)
// Keywords: heap, max heap, min heap, heapify, insert, extract max, build heap, priority
// NOTE: for heap SORT say "heap sort" - this file is the heap structure itself.
// No scenario: complete class plus main() exercising every operation.
#include <iostream>
using namespace std;

const int CAPACITY = 100;

class MaxHeap {
private:
    int data[CAPACITY];
    int count;

    void siftUp(int index) {
        while (index > 0) {
            int parent = (index - 1) / 2;
            if (data[parent] >= data[index]) break;
            swapValues(parent, index);
            index = parent;
        }
    }

    void siftDown(int index) {
        while (true) {
            int left = 2 * index + 1;
            int right = 2 * index + 2;
            int largest = index;
            if (left < count && data[left] > data[largest]) largest = left;
            if (right < count && data[right] > data[largest]) largest = right;
            if (largest == index) break;
            swapValues(index, largest);
            index = largest;
        }
    }

    void swapValues(int first, int second) {
        int hold = data[first]; data[first] = data[second]; data[second] = hold;
    }

public:
    MaxHeap() { count = 0; }

    bool isEmpty() const { return count == 0; }
    bool isFull()  const { return count >= CAPACITY; }
    int  size()    const { return count; }

    void insert(int value) {
        if (isFull()) { cout << "Heap is full" << endl; return; }
        data[count] = value;
        siftUp(count);
        count++;
    }

    int peekMax() const {
        if (isEmpty()) { cout << "Heap is empty" << endl; return -1; }
        return data[0];
    }

    int extractMax() {
        if (isEmpty()) { cout << "Heap is empty" << endl; return -1; }
        int top = data[0];
        data[0] = data[count - 1];
        count--;
        if (count > 0) siftDown(0);
        return top;
    }

    void buildHeap(int values[], int total) {     // bottom up heapify, O(n)
        count = 0;
        for (int i = 0; i < total && i < CAPACITY; i++) data[count++] = values[i];
        for (int i = count / 2 - 1; i >= 0; i--) siftDown(i);
    }

    void heapSort() {                             // in place: destroys the heap order
        int saved = count;
        while (count > 1) {
            swapValues(0, count - 1);
            count--;
            siftDown(0);
        }
        count = saved;
    }

    void display() const {
        cout << "level order: ";
        for (int i = 0; i < count; i++) cout << data[i] << " ";
        cout << endl;
    }
};

class MinHeap {                     // same picture, comparisons reversed
private:
    int data[CAPACITY];
    int count;

    void siftUp(int index) {
        while (index > 0) {
            int parent = (index - 1) / 2;
            if (data[parent] <= data[index]) break;
            int hold = data[parent]; data[parent] = data[index]; data[index] = hold;
            index = parent;
        }
    }

    void siftDown(int index) {
        while (true) {
            int left = 2 * index + 1, right = 2 * index + 2, smallest = index;
            if (left < count && data[left] < data[smallest]) smallest = left;
            if (right < count && data[right] < data[smallest]) smallest = right;
            if (smallest == index) break;
            int hold = data[smallest]; data[smallest] = data[index]; data[index] = hold;
            index = smallest;
        }
    }

public:
    MinHeap() { count = 0; }
    bool isEmpty() const { return count == 0; }
    int  size() const { return count; }

    void insert(int value) {
        data[count] = value;
        siftUp(count);
        count++;
    }

    int extractMin() {
        if (count == 0) { cout << "Heap is empty" << endl; return -1; }
        int top = data[0];
        data[0] = data[count - 1];
        count--;
        if (count > 0) siftDown(0);
        return top;
    }

    int peekMin() const { return count ? data[0] : -1; }

    void display() const {
        cout << "min heap    : ";
        for (int i = 0; i < count; i++) cout << data[i] << " ";
        cout << endl;
    }
};

int main() {
    MaxHeap heap;
    heap.insert(35);
    heap.insert(10);
    heap.insert(50);
    heap.insert(20);
    heap.insert(45);
    heap.display();
    cout << "max          : " << heap.peekMax() << endl;
    cout << "size         : " << heap.size() << endl;
    cout << "extractMax   : " << heap.extractMax() << endl;
    heap.display();

    heap.heapSort();                  // ascending, and it is no longer a heap
    cout << "after heapSort (ascending): ";
    heap.display();

    int values[] = {4, 18, 1, 33, 9, 25};
    MaxHeap built;
    built.buildHeap(values, 6);
    cout << "buildHeap    : "; built.display();
    cout << "extract order: ";
    while (!built.isEmpty()) cout << built.extractMax() << " ";
    cout << endl;

    MinHeap small;
    small.insert(7); small.insert(2); small.insert(9); small.insert(1);
    small.display();
    cout << "min          : " << small.peekMin() << endl;
    cout << "drain        : ";
    while (!small.isEmpty()) cout << small.extractMin() << " ";
    cout << endl;
    system("pause");
    return 0;
}
