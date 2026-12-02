// KEYWORDS: bank account list customer insert delete search linked list
// Bank account list
// Scenario: Bank account list. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

class AccountListNode {
public:
    string data;
    AccountListNode* next;

    AccountListNode(string value) {
        data = value;
        next = NULL;
    }
};

class AccountList {
private:
    AccountListNode* head;
    AccountListNode* tail;
    int count;

public:
    AccountList() {
        // head is the first node, tail the last one, so insertEnd is O(1).
        head = NULL;
        tail = NULL;
        count = 0;
    }

    ~AccountList() {
        while (!isEmpty()) {
            deleteFront();
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertFront(string value) {
        AccountListNode* fresh = new AccountListNode(value);
        fresh->next = head;
        head = fresh;
        if (tail == NULL) {
            tail = fresh;
        }
        count++;
    }

    void insertEnd(string value) {
        AccountListNode* fresh = new AccountListNode(value);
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
        AccountListNode* walk = head;
        for (int i = 1; i < position - 1; i++) {
            walk = walk->next;
        }
        AccountListNode* fresh = new AccountListNode(value);
        fresh->next = walk->next;
        walk->next = fresh;
        count++;
    }

    void deleteFront() {
        if (isEmpty()) {
            cout << "List is empty: nothing to delete at the front" << endl;
            return;
        }
        AccountListNode* old = head;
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
        AccountListNode* walk = head;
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
        AccountListNode* walk = head;
        for (int i = 1; i < position - 1; i++) {
            walk = walk->next;
        }
        AccountListNode* old = walk->next;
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
        AccountListNode* walk = head;
        while (walk->next != NULL && walk->next->data != value) {
            walk = walk->next;
        }
        if (walk->next == NULL) {
            cout << "Value not found in the list" << endl;
            return;
        }
        AccountListNode* old = walk->next;
        walk->next = old->next;
        if (old == tail) {
            tail = walk;
        }
        delete old;
        count--;
    }

    bool search(string value) {
        AccountListNode* walk = head;
        while (walk != NULL) {
            if (walk->data == value) {
                return true;
            }
            walk = walk->next;
        }
        return false;
    }

    void reverse() {
        AccountListNode* previous = NULL;
        AccountListNode* walk = head;
        tail = head;
        while (walk != NULL) {
            AccountListNode* nextNode = walk->next;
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
        AccountListNode* walk = head;
        while (walk != NULL) {
            cout << walk->data << " -> ";
            walk = walk->next;
        }
        cout << "NULL" << endl;
    }
};

int main() {
    AccountList list;

    list.insertEnd("A-101");
    list.insertEnd("A-102");
    list.insertFront("A-103");
    list.insertAt(2, "A-104");
    list.display();

    cout << "Size: " << list.size() << endl;
    cout << "Search result: " << (list.search("A-102") ? "found" : "not found") << endl;
    cout << "Search missing: " << (list.search("ZZZ") ? "found" : "not found") << endl;

    list.deleteFront();
    list.deleteEnd();
    list.deleteValue("A-104");
    list.display();

    list.reverse();
    list.display();

    system("pause");
    return 0;
}
