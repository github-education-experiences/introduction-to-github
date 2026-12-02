// KEYWORDS: merge two sorted lists prices ascending linked combine
// Merge two sorted price lists
// Scenario: Merge two sorted price lists. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class PriceListNode {
public:
    int data;
    PriceListNode* next;

    PriceListNode(int value) {
        data = value;
        next = NULL;
    }
};

class PriceList {
private:
    PriceListNode* head;
    int count;

public:
    PriceList() {
        // A sorted list is kept in ascending order at all times.
        head = NULL;
        count = 0;
    }

    ~PriceList() {
        while (head != NULL) {
            PriceListNode* old = head;
            head = head->next;
            delete old;
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertSorted(int value) {
        PriceListNode* fresh = new PriceListNode(value);
        if (head == NULL || value < head->data) {
            fresh->next = head;
            head = fresh;
            count++;
            return;
        }
        PriceListNode* walk = head;
        while (walk->next != NULL && walk->next->data < value) {
            walk = walk->next;
        }
        fresh->next = walk->next;
        walk->next = fresh;
        count++;
    }

    void insertRaw(int value) {
        // Used by main() to build the two input lists in the paper's order.
        PriceListNode* fresh = new PriceListNode(value);
        fresh->next = head;
        head = fresh;
        count++;
    }

    PriceListNode* getHead() {
        return head;
    }

    void setHead(PriceListNode* node) {
        head = node;
    }

    static PriceListNode* merge(PriceListNode* first, PriceListNode* second) {
        // Walk both lists once, always taking the smaller front node.
        PriceListNode* merged = NULL;
        PriceListNode* tail = NULL;
        while (first != NULL && second != NULL) {
            PriceListNode* pick = NULL;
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
        PriceListNode* rest = (first != NULL) ? first : second;
        if (merged == NULL) {
            return rest;
        }
        tail->next = rest;
        return merged;
    }

    void sortList() {
        // Simple insertion rebuild, used when the input arrived unsorted.
        PriceListNode* sorted = NULL;
        PriceListNode* walk = head;
        while (walk != NULL) {
            PriceListNode* nextNode = walk->next;
            if (sorted == NULL || walk->data < sorted->data) {
                walk->next = sorted;
                sorted = walk;
            } else {
                PriceListNode* spot = sorted;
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
        PriceListNode* walk = head;
        PriceListNode* previous = NULL;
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
        PriceListNode* walk = head;
        while (walk != NULL) {
            cout << walk->data << " -> ";
            walk = walk->next;
        }
        cout << "NULL" << endl;
    }
};

int main() {
    PriceList first;
    PriceList second;

    first.insertSorted(15);
    first.insertSorted(35);
    second.insertSorted(25);
    second.insertSorted(45);

    cout << "First  : ";
    first.display();
    cout << "Second : ";
    second.display();

    PriceList merged;
    merged.setHead(PriceList::merge(first.getHead(), second.getHead()));
    first.setHead(NULL);
    second.setHead(NULL);
    cout << "Merged : ";
    merged.display();

    system("pause");
    return 0;
}
