// KEYWORDS: merge two sorted linked lists marks ascending combine
// Merge two sorted marks lists
// Scenario: Merge two sorted marks lists. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class MarksListNode {
public:
    int data;
    MarksListNode* next;

    MarksListNode(int value) {
        data = value;
        next = NULL;
    }
};

class MarksList {
private:
    MarksListNode* head;
    int count;

public:
    MarksList() {
        // A sorted list is kept in ascending order at all times.
        head = NULL;
        count = 0;
    }

    ~MarksList() {
        while (head != NULL) {
            MarksListNode* old = head;
            head = head->next;
            delete old;
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertSorted(int value) {
        MarksListNode* fresh = new MarksListNode(value);
        if (head == NULL || value < head->data) {
            fresh->next = head;
            head = fresh;
            count++;
            return;
        }
        MarksListNode* walk = head;
        while (walk->next != NULL && walk->next->data < value) {
            walk = walk->next;
        }
        fresh->next = walk->next;
        walk->next = fresh;
        count++;
    }

    void insertRaw(int value) {
        // Used by main() to build the two input lists in the paper's order.
        MarksListNode* fresh = new MarksListNode(value);
        fresh->next = head;
        head = fresh;
        count++;
    }

    MarksListNode* getHead() {
        return head;
    }

    void setHead(MarksListNode* node) {
        head = node;
    }

    static MarksListNode* merge(MarksListNode* first, MarksListNode* second) {
        // Walk both lists once, always taking the smaller front node.
        MarksListNode* merged = NULL;
        MarksListNode* tail = NULL;
        while (first != NULL && second != NULL) {
            MarksListNode* pick = NULL;
            if (first->data <= second->data) {
                pick = first;
                first = first->next;
            } else {
                pick = second;
                second = second->next;
            }
            pick->next = NULL;
            if (merged == NULL) {
                merged = tail = pick;
            } else {
                tail->next = pick;
                tail = pick;
            }
        }
        MarksListNode* rest = (first != NULL) ? first : second;
        if (merged == NULL) {
            return rest;
        }
        tail->next = rest;
        return merged;
    }

    void sortList() {
        // Simple insertion rebuild, used when the input arrived unsorted.
        MarksListNode* sorted = NULL;
        MarksListNode* walk = head;
        while (walk != NULL) {
            MarksListNode* nextNode = walk->next;
            if (sorted == NULL || walk->data < sorted->data) {
                walk->next = sorted;
                sorted = walk;
            } else {
                MarksListNode* spot = sorted;
                while (spot->next != NULL && spot->next->data < walk->data) {
                    spot = spot->next;
                }
                walk->next = spot->next;
                spot->next = walk;
            }
            walk = nextNode;
        }
        head = sorted;
    }

    void remove(int value) {
        MarksListNode* walk = head;
        MarksListNode* previous = NULL;
        while (walk != NULL && walk->data != value) {
            previous = walk;
            walk = walk->next;
        }
        if (walk == NULL) {
            cout << "Value not found in the list" << endl;
            return;
        }
        if (previous == NULL) {
            head = walk->next;
        } else {
            previous->next = walk->next;
        }
        delete walk;
        count--;
    }

    int size() {
        return count;
    }

    void display() {
        if (isEmpty()) {
            cout << "List is empty" << endl;
            return;
        }
        MarksListNode* walk = head;
        while (walk != NULL) {
            cout << walk->data << " -> ";
            walk = walk->next;
        }
        cout << "NULL" << endl;
    }
};

int main() {
    MarksList first;
    MarksList second;

    first.insertSorted(10);
    first.insertSorted(30);
    second.insertSorted(20);
    second.insertSorted(40);

    cout << "First  : ";
    first.display();
    cout << "Second : ";
    second.display();

    MarksList merged;
    merged.setHead(MarksList::merge(first.getHead(), second.getHead()));
    first.setHead(NULL);
    second.setHead(NULL);
    cout << "Merged : ";
    merged.display();

    system("pause");
    return 0;
}
