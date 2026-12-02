// KEYWORDS: loop detection cycle start corrupted linked list pointer
// Corrupted list with a loop
// Scenario: Corrupted list with a loop. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class CorruptListNode {
public:
    int data;
    CorruptListNode* next;

    CorruptListNode(int value) {
        data = value;
        next = NULL;
    }
};

class CorruptList {
private:
    CorruptListNode* head;
    int count;

public:
    CorruptList() {
        // Floyd's method uses two pointers walking at different speeds.
        head = NULL;
        count = 0;
    }

    ~CorruptList() {
        while (count > 0 && head != NULL) {
            CorruptListNode* old = head;
            head = head->next;
            delete old;
            count--;
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertEnd(int value) {
        CorruptListNode* fresh = new CorruptListNode(value);
        if (head == NULL) {
            head = fresh;
        } else {
            CorruptListNode* walk = head;
            while (walk->next != NULL) {
                walk = walk->next;
            }
            walk->next = fresh;
        }
        count++;
    }

    void createLoop(int position) {
        // Link the last node back to node number position (1 based).
        if (position < 1 || position > count) {
            cout << "Position not found: cannot create the loop" << endl;
            return;
        }
        CorruptListNode* target = head;
        for (int i = 1; i < position; i++) {
            target = target->next;
        }
        CorruptListNode* last = head;
        while (last->next != NULL) {
            last = last->next;
        }
        last->next = target;
    }

    bool hasLoop() {
        CorruptListNode* slow = head;
        CorruptListNode* fast = head;
        while (fast != NULL && fast->next != NULL) {
            slow = slow->next;
            fast = fast->next->next;
            if (slow == fast) {
                return true;
            }
        }
        return false;
    }

    CorruptListNode* loopStart() {
        // Once the pointers meet, restart one at head: they meet at the entry.
        CorruptListNode* slow = head;
        CorruptListNode* fast = head;
        while (fast != NULL && fast->next != NULL) {
            slow = slow->next;
            fast = fast->next->next;
            if (slow == fast) {
                slow = head;
                while (slow != fast) {
                    slow = slow->next;
                    fast = fast->next;
                }
                return slow;
            }
        }
        return NULL;
    }

    int loopLength() {
        CorruptListNode* entry = loopStart();
        if (entry == NULL) {
            return 0;
        }
        CorruptListNode* walk = entry->next;
        int length = 1;
        while (walk != entry) {
            walk = walk->next;
            length++;
        }
        return length;
    }

    void display() {
        if (isEmpty()) {
            cout << "List is empty" << endl;
            return;
        }
        cout << "List: ";
        CorruptListNode* walk = head;
        for (int i = 0; i < count; i++) {
            cout << walk->data << " -> ";
            walk = walk->next;
        }
        cout << "NULL" << endl;
    }
};

int main() {
    CorruptList list;

    list.insertEnd(101);
    list.insertEnd(102);
    list.insertEnd(103);
    list.insertEnd(104);
    list.insertEnd(50);
    list.display();

    cout << "Loop present: " << (list.hasLoop() ? "yes" : "no") << endl;

    list.createLoop(2);
    cout << "Loop present after linking: " << (list.hasLoop() ? "yes" : "no") << endl;

    CorruptListNode* entry = list.loopStart();
    if (entry == NULL) {
        cout << "Loop start not found: the list has no loop" << endl;
    } else {
        cout << "Loop starts at node with value " << entry->data << endl;
        cout << "Loop length: " << list.loopLength() << endl;
    }

    list.createLoop(99);

    system("pause");
    return 0;
}
