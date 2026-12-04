// TEMPLATE: array operations (insert, delete, search, update, traverse, reverse)
// Keywords: array, insertion, deletion, traversal, linear search, update, reverse
// No scenario: every operation is written once, main() shows all of them.
#include <iostream>
using namespace std;

const int CAPACITY = 50;

class ArrayOps {
private:
    int data[CAPACITY];
    int count;

public:
    ArrayOps() { count = 0; }

    bool isFull()  const { return count >= CAPACITY; }
    bool isEmpty() const { return count == 0; }
    int  size()    const { return count; }

    void insertAt(int index, int value) {
        if (isFull()) { cout << "Array is full" << endl; return; }
        if (index < 0 || index > count) { cout << "Bad index " << index << endl; return; }
        for (int i = count; i > index; i--) data[i] = data[i - 1];
        data[index] = value;
        count++;
    }

    void insertEnd(int value) { insertAt(count, value); }

    void insertStart(int value) { insertAt(0, value); }

    int deleteAt(int index) {
        if (isEmpty()) { cout << "Array is empty" << endl; return -1; }
        if (index < 0 || index >= count) { cout << "Bad index " << index << endl; return -1; }
        int removed = data[index];
        for (int i = index; i < count - 1; i++) data[i] = data[i + 1];
        count--;
        return removed;
    }

    int search(int value) const {
        for (int i = 0; i < count; i++) if (data[i] == value) return i;
        return -1;
    }

    bool update(int index, int value) {
        if (index < 0 || index >= count) return false;
        data[index] = value;
        return true;
    }

    int at(int index) const { return (index >= 0 && index < count) ? data[index] : -1; }

    void reverse() {
        for (int i = 0, j = count - 1; i < j; i++, j--) {
            int hold = data[i]; data[i] = data[j]; data[j] = hold;
        }
    }

    int maximum() const {
        if (isEmpty()) return -1;
        int best = data[0];
        for (int i = 1; i < count; i++) if (data[i] > best) best = data[i];
        return best;
    }

    int minimum() const {
        if (isEmpty()) return -1;
        int best = data[0];
        for (int i = 1; i < count; i++) if (data[i] < best) best = data[i];
        return best;
    }

    int sum() const {
        int total = 0;
        for (int i = 0; i < count; i++) total += data[i];
        return total;
    }

    void display() const {
        cout << "[ ";
        for (int i = 0; i < count; i++) cout << data[i] << " ";
        cout << "]" << endl;
    }
};

void show(ArrayOps list) {          // pass by value: the caller is not changed
    list.display();
}

int main() {
    ArrayOps list;

    list.insertEnd(10);
    list.insertEnd(20);
    list.insertEnd(30);
    list.insertStart(5);
    list.insertAt(2, 15);
    cout << "after inserts   : "; list.display();

    cout << "search 20       : index " << list.search(20) << endl;
    cout << "search 99       : index " << list.search(99) << endl;

    list.update(0, 7);
    cout << "after update    : "; list.display();

    cout << "deleted index 3 : " << list.deleteAt(3) << endl;
    cout << "after delete    : "; list.display();

    list.reverse();
    cout << "after reverse   : "; list.display();

    cout << "size            : " << list.size() << endl;
    cout << "sum             : " << list.sum() << endl;
    cout << "max / min       : " << list.maximum() << " / " << list.minimum() << endl;
    cout << "copy shown      : "; show(list);
    cout << "original kept   : "; list.display();
    system("pause");
    return 0;
}
