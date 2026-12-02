// KEYWORDS: contact phone list name insert delete search linked list
// Phone contact list
// Scenario: Phone contact list. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

class ContactListNode {
public:
    string data;
    ContactListNode* next;

    ContactListNode(string value) {
        data = value;
        next = NULL;
    }
};

class ContactList {
private:
    ContactListNode* head;
    ContactListNode* tail;
    int count;

public:
    ContactList() {
        // head is the first node, tail the last one, so insertEnd is O(1).
        head = NULL;
        tail = NULL;
        count = 0;
    }

    ~ContactList() {
        while (!isEmpty()) {
            deleteFront();
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertFront(string value) {
        ContactListNode* fresh = new ContactListNode(value);
        fresh->next = head;
        head = fresh;
        if (tail == NULL) {
            tail = fresh;
        }
        count++;
    }

    void insertEnd(string value) {
        ContactListNode* fresh = new ContactListNode(value);
        if (isEmpty()) {
            head = tail = fresh;
        } else {
            tail->next = fresh;
            tail = fresh;
        }
        count++;
    }

    void insertAt(int position, string value) {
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
        ContactListNode* walk = head;
        for (int i = 1; i < position - 1; i++) {
            walk = walk->next;
        }
        ContactListNode* fresh = new ContactListNode(value);
        fresh->next = walk->next;
        walk->next = fresh;
        count++;
    }

    void deleteFront() {
        if (isEmpty()) {
            cout << "List is empty: nothing to delete at the front" << endl;
            return;
        }
        ContactListNode* old = head;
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
        ContactListNode* walk = head;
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
        ContactListNode* walk = head;
        for (int i = 1; i < position - 1; i++) {
            walk = walk->next;
        }
        ContactListNode* old = walk->next;
        walk->next = old->next;
        delete old;
        count--;
    }

    void deleteValue(string value) {
        if (isEmpty()) {
            cout << "List is empty: value not found" << endl;
            return;
        }
        if (head->data == value) {
            deleteFront();
            return;
        }
        ContactListNode* walk = head;
        while (walk->next != NULL && walk->next->data != value) {
            walk = walk->next;
        }
        if (walk->next == NULL) {
            cout << "Value not found in the list" << endl;
            return;
        }
        ContactListNode* old = walk->next;
        walk->next = old->next;
        if (old == tail) {
            tail = walk;
        }
        delete old;
        count--;
    }

    bool search(string value) {
        ContactListNode* walk = head;
        while (walk != NULL) {
            if (walk->data == value) {
                return true;
            }
            walk = walk->next;
        }
        return false;
    }

    void reverse() {
        ContactListNode* previous = NULL;
        ContactListNode* walk = head;
        tail = head;
        while (walk != NULL) {
            ContactListNode* nextNode = walk->next;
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
        ContactListNode* walk = head;
        while (walk != NULL) {
            cout << walk->data << " -> ";
            walk = walk->next;
        }
        cout << "NULL" << endl;
    }
};

int main() {
    ContactList list;

    list.insertEnd("Ali");
    list.insertEnd("Sara");
    list.insertFront("Bilal");
    list.insertAt(2, "Hina");
    list.display();

    cout << "Size: " << list.size() << endl;
    cout << "Search result: " << (list.search("Sara") ? "found" : "not found") << endl;
    cout << "Search missing: " << (list.search("ZZZ") ? "found" : "not found") << endl;

    list.deleteFront();
    list.deleteEnd();
    list.deleteValue("Hina");
    list.display();

    list.reverse();
    list.display();

    system("pause");
    return 0;
}
