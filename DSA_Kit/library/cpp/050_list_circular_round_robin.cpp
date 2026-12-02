// KEYWORDS: round robin circular list process scheduling ring
// Round robin process ring
// Scenario: Round robin process ring. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class ProcessRingNode {
public:
    int data;
    ProcessRingNode* next;

    ProcessRingNode(int value) {
        data = value;
        next = NULL;
    }
};

class ProcessRing {
private:
    ProcessRingNode* head;
    ProcessRingNode* tail;
    int count;

public:
    ProcessRing() {
        // The last node points back to head, so the ring never ends in NULL.
        head = NULL;
        tail = NULL;
        count = 0;
    }

    ~ProcessRing() {
        while (!isEmpty()) {
            deleteValue(head->data);
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertEnd(int value) {
        ProcessRingNode* fresh = new ProcessRingNode(value);
        if (isEmpty()) {
            head = tail = fresh;
            fresh->next = fresh;
        } else {
            fresh->next = head;
            tail->next = fresh;
            tail = fresh;
        }
        count++;
    }

    void deleteValue(int value) {
        if (isEmpty()) {
            cout << "List is empty: value not found" << endl;
            return;
        }
        ProcessRingNode* walk = head;
        ProcessRingNode* previous = tail;
        for (int i = 0; i < count; i++) {
            if (walk->data == value) {
                if (count == 1) {
                    head = tail = NULL;
                } else {
                    previous->next = walk->next;
                    if (walk == head) {
                        head = walk->next;
                    }
                    if (walk == tail) {
                        tail = previous;
                    }
                }
                delete walk;
                count--;
                return;
            }
            previous = walk;
            walk = walk->next;
        }
        cout << "Value not found in the list" << endl;
    }

    void display() {
        if (isEmpty()) {
            cout << "List is empty" << endl;
            return;
        }
        cout << "Circular list: ";
        ProcessRingNode* walk = head;
        for (int i = 0; i < count; i++) {
            cout << walk->data << " -> ";
            walk = walk->next;
        }
        cout << "(back to " << head->data << ")" << endl;
    }

    int size() {
        return count;
    }

    // Josephus style elimination: count around the ring and remove every k-th.
    void eliminate(int step) {
        if (step < 1 || isEmpty()) {
            cout << "Invalid step for elimination" << endl;
            return;
        }
        ProcessRingNode* walk = head;
        ProcessRingNode* previous = tail;
        while (count > 1) {
            for (int i = 1; i < step; i++) {
                previous = walk;
                walk = walk->next;
            }
            cout << "Eliminated: " << walk->data << endl;
            previous->next = walk->next;
            if (walk == head) {
                head = walk->next;
            }
            if (walk == tail) {
                tail = previous;
            }
            delete walk;
            count--;
            walk = previous->next;
        }
        head = tail = walk;
        walk->next = walk;
        cout << "Last one left: " << head->data << endl;
    }
};

int main() {
    ProcessRing list;

    list.insertEnd(1001);
    list.insertEnd(1002);
    list.insertEnd(1003);
    list.insertEnd(1004);
    list.display();

    list.deleteValue(1002);
    list.display();
    cout << "Size: " << list.size() << endl;

    list.eliminate(2);

    system("pause");
    return 0;
}
