// KEYWORDS: detect loop cycle start floyd linked list roll numbers
// Loop in a roll number list
// Scenario: Loop in a roll number list. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class RollListNode {
public:
    int data;
    RollListNode* next;

    RollListNode(int value) {
        data = value;
        next = NULL;
    }
};

class RollList {
private:
    RollListNode* head;
    int count;

public:
    RollList() {
        // Floyd's method uses two pointers walking at different speeds.
        head = NULL;
        count = 0;
    }

    ~RollList() {
        while (count > 0 && head != NULL) {
            RollListNode* old = head;
            head = head->next;
            delete old;
            count--;
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertEnd(int value) {
        RollListNode* fresh = new RollListNode(value);
        if (head == NULL) {
            head = fresh;
        } else {
            RollListNode* walk = head;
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
        RollListNode* target = head;
        for (int i = 1; i < position; i++) {
            target = target->next;
        }
        RollListNode* last = head;
        while (last->next != NULL) {
            last = last->next;
        }
        last->next = target;
    }

    bool hasLoop() {
        RollListNode* slow = head;
        RollListNode* fast = head;
        while (fast != NULL && fast->next != NULL) {
            slow = slow->next;
            fast = fast->next->next;
            if (slow == fast) {
                return true;
            }
        }
        return false;
    }

    RollListNode* loopStart() {
        // Once the pointers meet, restart one at head: they meet at the entry.
        RollListNode* slow = head;
        RollListNode* fast = head;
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
        RollListNode* entry = loopStart();
        if (entry == NULL) {
            return 0;
        }
        RollListNode* walk = entry->next;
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
        RollListNode* walk = head;
        for (int i = 0; i < count; i++) {
            cout << walk->data << " -> ";
            walk = walk->next;
        }
        cout << "NULL" << endl;
    }
};

int main() {
    RollList list;

    list.insertEnd(11);
    list.insertEnd(22);
    list.insertEnd(33);
    list.insertEnd(44);
    list.insertEnd(50);
    list.display();

    cout << "Loop present: " << (list.hasLoop() ? "yes" : "no") << endl;

    list.createLoop(2);
    cout << "Loop present after linking: " << (list.hasLoop() ? "yes" : "no") << endl;

    RollListNode* entry = list.loopStart();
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
