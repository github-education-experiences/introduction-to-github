// KEYWORDS: browser tab doubly linked list forward backward navigation
// Browser tabs walked both ways
// Scenario: Browser tabs walked both ways. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

class TabListNode {
public:
    string data;
    TabListNode* next;
    TabListNode* previous;

    TabListNode(string value) {
        data = value;
        next = NULL;
        previous = NULL;
    }
};

class TabList {
private:
    TabListNode* head;
    TabListNode* tail;
    int count;

public:
    TabList() {
        // Two links per node let us walk in both directions in O(1) per step.
        head = NULL;
        tail = NULL;
        count = 0;
    }

    ~TabList() {
        while (!isEmpty()) {
            deleteEnd();
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertEnd(string value) {
        TabListNode* fresh = new TabListNode(value);
        if (isEmpty()) {
            head = tail = fresh;
        } else {
            fresh->previous = tail;
            tail->next = fresh;
            tail = fresh;
        }
        count++;
    }

    void insertFront(string value) {
        TabListNode* fresh = new TabListNode(value);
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
        TabListNode* old = tail;
        tail = tail->previous;
        if (tail == NULL) {
            head = NULL;
        } else {
            tail->next = NULL;
        }
        delete old;
        count--;
    }

    void deleteValue(string value) {
        TabListNode* walk = head;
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
        TabListNode* walk = head;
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
        TabListNode* walk = tail;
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
    TabList list;

    list.insertEnd("home");
    list.insertEnd("mail");
    list.insertFront("docs");
    list.insertEnd("news");
    list.displayForward();
    list.displayBackward();

    list.deleteEnd();
    list.deleteValue("mail");
    list.displayForward();
    list.displayBackward();
    cout << "Size: " << list.size() << endl;

    list.deleteValue("ZZZ");

    system("pause");
    return 0;
}
