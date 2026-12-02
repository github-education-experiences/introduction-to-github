// KEYWORDS: student record list insert delete search reverse linked list
// Student record list
// Scenario: Student record list. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class StudentListNode {
public:
    int data;
    StudentListNode* next;

    StudentListNode(int value) {
        data = value;
        next = NULL;
    }
};

class StudentList {
private:
    StudentListNode* head;
    StudentListNode* tail;
    int count;

public:
    StudentList() {
        // head is the first node, tail the last one, so insertEnd is O(1).
        head = NULL;
        tail = NULL;
        count = 0;
    }

    ~StudentList() {
        while (!isEmpty()) {
            deleteFront();
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertFront(int value) {
        StudentListNode* fresh = new StudentListNode(value);
        fresh->next = head;
        head = fresh;
        if (tail == NULL) {
            tail = fresh;
        }
        count++;
    }

    void insertEnd(int value) {
        StudentListNode* fresh = new StudentListNode(value);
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
        StudentListNode* walk = head;
        for (int i = 1; i < position - 1; i++) {
            walk = walk->next;
        }
        StudentListNode* fresh = new StudentListNode(value);
        fresh->next = walk->next;
        walk->next = fresh;
        count++;
    }

    void deleteFront() {
        if (isEmpty()) {
            cout << "List is empty: nothing to delete at the front" << endl;
            return;
        }
        StudentListNode* old = head;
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
        StudentListNode* walk = head;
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
        StudentListNode* walk = head;
        for (int i = 1; i < position - 1; i++) {
            walk = walk->next;
        }
        StudentListNode* old = walk->next;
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
        StudentListNode* walk = head;
        while (walk->next != NULL && walk->next->data != value) {
            walk = walk->next;
        }
        if (walk->next == NULL) {
            cout << "Value not found in the list" << endl;
            return;
        }
        StudentListNode* old = walk->next;
        walk->next = old->next;
        if (old == tail) {
            tail = walk;
        }
        delete old;
        count--;
    }

    bool search(int value) {
        StudentListNode* walk = head;
        while (walk != NULL) {
            if (walk->data == value) {
                return true;
            }
            walk = walk->next;
        }
        return false;
    }

    void reverse() {
        StudentListNode* previous = NULL;
        StudentListNode* walk = head;
        tail = head;
        while (walk != NULL) {
            StudentListNode* nextNode = walk->next;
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
        StudentListNode* walk = head;
        while (walk != NULL) {
            cout << walk->data << " -> ";
            walk = walk->next;
        }
        cout << "NULL" << endl;
    }
};

int main() {
    StudentList list;

    list.insertEnd(11);
    list.insertEnd(22);
    list.insertFront(33);
    list.insertAt(2, 44);
    list.display();

    cout << "Size: " << list.size() << endl;
    cout << "Search result: " << (list.search(22) ? "found" : "not found") << endl;
    cout << "Search missing: " << (list.search(999) ? "found" : "not found") << endl;

    list.deleteFront();
    list.deleteEnd();
    list.deleteValue(44);
    list.display();

    list.reverse();
    list.display();

    system("pause");
    return 0;
}
