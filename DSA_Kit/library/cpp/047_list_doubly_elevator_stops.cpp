// KEYWORDS: elevator floor stop doubly linked list up down
// Elevator stop list
// Scenario: Elevator stop list. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class StopListNode {
public:
    int data;
    StopListNode* next;
    StopListNode* previous;

    StopListNode(int value) {
        data = value;
        next = NULL;
        previous = NULL;
    }
};

class StopList {
private:
    StopListNode* head;
    StopListNode* tail;
    int count;

public:
    StopList() {
        // Two links per node let us walk in both directions in O(1) per step.
        head = NULL;
        tail = NULL;
        count = 0;
    }

    ~StopList() {
        while (!isEmpty()) {
            deleteEnd();
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertEnd(int value) {
        StopListNode* fresh = new StopListNode(value);
        if (isEmpty()) {
            head = tail = fresh;
        } else {
            fresh->previous = tail;
            tail->next = fresh;
            tail = fresh;
        }
        count++;
    }

    void insertFront(int value) {
        StopListNode* fresh = new StopListNode(value);
        if (isEmpty()) {
            head = tail = fresh;
        } else {
            fresh->next = head;
            head->previous = fresh;
            head = fresh;
        }
        count++;
    }

    void deleteEnd() {
        if (isEmpty()) {
            cout << "List is empty: nothing to delete at the end" << endl;
            return;
        }
        StopListNode* old = tail;
        tail = tail->previous;
        if (tail == NULL) {
            head = NULL;
        } else {
            tail->next = NULL;
        }
        delete old;
        count--;
    }

    void deleteValue(int value) {
        StopListNode* walk = head;
        while (walk != NULL && walk->data != value) {
            walk = walk->next;
        }
        if (walk == NULL) {
            cout << "Value not found in the list" << endl;
            return;
        }
        if (walk->previous != NULL) {
            walk->previous->next = walk->next;
        } else {
            head = walk->next;
        }
        if (walk->next != NULL) {
            walk->next->previous = walk->previous;
        } else {
            tail = walk->previous;
        }
        delete walk;
        count--;
    }

    void displayForward() {
        if (isEmpty()) {
            cout << "List is empty" << endl;
            return;
        }
        cout << "Forward : ";
        StopListNode* walk = head;
        while (walk != NULL) {
            cout << walk->data << " <-> ";
            walk = walk->next;
        }
        cout << "NULL" << endl;
    }

    void displayBackward() {
        if (isEmpty()) {
            cout << "List is empty" << endl;
            return;
        }
        cout << "Backward: ";
        StopListNode* walk = tail;
        while (walk != NULL) {
            cout << walk->data << " <-> ";
            walk = walk->previous;
        }
        cout << "NULL" << endl;
    }

    int size() {
        return count;
    }
};

int main() {
    StopList list;

    list.insertEnd(1);
    list.insertEnd(4);
    list.insertFront(7);
    list.insertEnd(10);
    list.displayForward();
    list.displayBackward();

    list.deleteEnd();
    list.deleteValue(4);
    list.displayForward();
    list.displayBackward();
    cout << "Size: " << list.size() << endl;

    list.deleteValue(999);

    system("pause");
    return 0;
}
