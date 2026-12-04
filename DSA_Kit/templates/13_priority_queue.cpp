// TEMPLATE: priority queue (heap backed, priority number + value)
// Keywords: priority queue, priority, triage, highest priority first, min priority
// No scenario: complete class plus main() exercising every operation.
#include <iostream>
using namespace std;

const int CAPACITY = 100;

struct Item {
    int priority;        // smaller number = served first
    int value;
};

class PriorityQueue {
private:
    Item heap[CAPACITY];
    int count;

    void siftUp(int index) {
        while (index > 0) {
            int parent = (index - 1) / 2;
            if (heap[parent].priority <= heap[index].priority) break;
            swapItems(parent, index);
            index = parent;
        }
    }

    void siftDown(int index) {
        while (true) {
            int left = 2 * index + 1, right = 2 * index + 2, best = index;
            if (left < count && heap[left].priority < heap[best].priority) best = left;
            if (right < count && heap[right].priority < heap[best].priority) best = right;
            if (best == index) break;
            swapItems(index, best);
            index = best;
        }
    }

    void swapItems(int first, int second) {
        Item hold = heap[first]; heap[first] = heap[second]; heap[second] = hold;
    }

public:
    PriorityQueue() { count = 0; }

    bool isEmpty() const { return count == 0; }
    int  size()    const { return count; }

    void insert(int value, int priority) {
        if (count >= CAPACITY) { cout << "Priority queue is full" << endl; return; }
        heap[count].value = value;
        heap[count].priority = priority;
        siftUp(count);
        count++;
    }

    Item peekTop() const {
        if (isEmpty()) { Item empty = {0, -1}; return empty; }
        return heap[0];
    }

    Item extractTop() {
        if (isEmpty()) { cout << "Priority queue is empty" << endl; Item empty = {0, -1}; return empty; }
        Item top = heap[0];
        heap[0] = heap[count - 1];
        count--;
        if (count > 0) siftDown(0);
        return top;
    }

    void display() const {
        cout << "heap order (value/priority): ";
        for (int i = 0; i < count; i++) cout << heap[i].value << "/" << heap[i].priority << " ";
        cout << endl;
    }
};

int main() {
    PriorityQueue queue;

    queue.insert(101, 5);            // patient 101, priority 5
    queue.insert(102, 1);            // most urgent
    queue.insert(103, 3);
    queue.insert(104, 2);
    queue.display();
    cout << "size          : " << queue.size() << endl;

    Item top = queue.peekTop();
    cout << "top           : value " << top.value << ", priority " << top.priority << endl;

    cout << "service order : ";
    while (!queue.isEmpty()) {
        Item item = queue.extractTop();
        cout << item.value << "(p" << item.priority << ") ";
    }
    cout << endl;

    Item empty = queue.extractTop();     // empty message
    cout << "empty returned: " << empty.value << endl;
    system("pause");
    return 0;
}
