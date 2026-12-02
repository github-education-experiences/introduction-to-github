// KEYWORDS: employee record list insert delete search employee id linked
// Employee record list
// Scenario: Employee record list. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class EmployeeListNode {
public:
    int data;
    EmployeeListNode* next;

    EmployeeListNode(int value) {
        data = value;
        next = NULL;
    }
};

class EmployeeList {
private:
    EmployeeListNode* head;
    EmployeeListNode* tail;
    int count;

public:
    EmployeeList() {
        // head is the first node, tail the last one, so insertEnd is O(1).
        head = NULL;
        tail = NULL;
        count = 0;
    }

    ~EmployeeList() {
        while (!isEmpty()) {
            deleteFront();
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertFront(int value) {
        EmployeeListNode* fresh = new EmployeeListNode(value);
        fresh->next = head;
        head = fresh;
        if (tail == NULL) {
            tail = fresh;
        }
        count++;
    }

    void insertEnd(int value) {
        EmployeeListNode* fresh = new EmployeeListNode(value);
        if (isEmpty()) {
            head = tail = fresh;
        } else {
            tail->next = fresh;
            tail = fresh;
        }
        count++;
    }

    void insertAt(int position, int value) {
        if (position < 1 || position > count + 1) {
            cout << "Invalid position: list has " << count << " items" << endl;
            return;
        }
        if (position == 1) {
            insertFront(value);
            return;
        }
        if (position == count + 1) {
            insertEnd(value);
            return;
        }
        EmployeeListNode* walk = head;
        for (int i = 1; i < position - 1; i++) {
            walk = walk->next;
        }
        EmployeeListNode* fresh = new EmployeeListNode(value);
        fresh->next = walk->next;
        walk->next = fresh;
        count++;
    }

    void deleteFront() {
        if (isEmpty()) {
            cout << "List is empty: nothing to delete at the front" << endl;
            return;
        }
        EmployeeListNode* old = head;
        head = head->next;
        delete old;
        count--;
        if (head == NULL) {
            tail = NULL;
        }
    }

    void deleteEnd() {
        if (isEmpty()) {
            cout << "List is empty: nothing to delete at the end" << endl;
            return;
        }
        if (head == tail) {
            delete head;
            head = tail = NULL;
            count--;
            return;
        }
        EmployeeListNode* walk = head;
        while (walk->next != tail) {
            walk = walk->next;
        }
        delete tail;
        tail = walk;
        tail->next = NULL;
        count--;
    }

    void deleteAt(int position) {
        if (isEmpty()) {
            cout << "List is empty: nothing to delete" << endl;
            return;
        }
        if (position < 1 || position > count) {
            cout << "Invalid position: list has " << count << " items" << endl;
            return;
        }
        if (position == 1) {
            deleteFront();
            return;
        }
        if (position == count) {
            deleteEnd();
            return;
        }
        EmployeeListNode* walk = head;
        for (int i = 1; i < position - 1; i++) {
            walk = walk->next;
        }
        EmployeeListNode* old = walk->next;
        walk->next = old->next;
        delete old;
        count--;
    }

    void deleteValue(int value) {
        if (isEmpty()) {
            cout << "List is empty: value not found" << endl;
            return;
        }
        if (head->data == value) {
            deleteFront();
            return;
        }
        EmployeeListNode* walk = head;
        while (walk->next != NULL && walk->next->data != value) {
            walk = walk->next;
        }
        if (walk->next == NULL) {
            cout << "Value not found in the list" << endl;
            return;
        }
        EmployeeListNode* old = walk->next;
        walk->next = old->next;
        if (old == tail) {
            tail = walk;
        }
        delete old;
        count--;
    }

    bool search(int value) {
        EmployeeListNode* walk = head;
        while (walk != NULL) {
            if (walk->data == value) {
                return true;
            }
            walk = walk->next;
        }
        return false;
    }

    void reverse() {
        EmployeeListNode* previous = NULL;
        EmployeeListNode* walk = head;
        tail = head;
        while (walk != NULL) {
            EmployeeListNode* nextNode = walk->next;
            walk->next = previous;
            previous = walk;
            walk = nextNode;
        }
        head = previous;
    }

    int size() {
        return count;
    }

    void display() {
        if (isEmpty()) {
            cout << "List is empty" << endl;
            return;
        }
        cout << "List: ";
        EmployeeListNode* walk = head;
        while (walk != NULL) {
            cout << walk->data << " -> ";
            walk = walk->next;
        }
        cout << "NULL" << endl;
    }
};

int main() {
    EmployeeList list;

    list.insertEnd(1001);
    list.insertEnd(1002);
    list.insertFront(1003);
    list.insertAt(2, 1004);
    list.display();

    cout << "Size: " << list.size() << endl;
    cout << "Search result: " << (list.search(1002) ? "found" : "not found") << endl;
    cout << "Search missing: " << (list.search(999) ? "found" : "not found") << endl;

    list.deleteFront();
    list.deleteEnd();
    list.deleteValue(1004);
    list.display();

    list.reverse();
    list.display();

    system("pause");
    return 0;
}
