// KEYWORDS: music track doubly linked list next previous forward backward
// Music player next and previous
// Scenario: Music player next and previous. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>
#include <string>
using namespace std;

class TrackListNode {
public:
    string data;
    TrackListNode* next;
    TrackListNode* previous;

    TrackListNode(string value) {
        data = value;
        next = NULL;
        previous = NULL;
    }
};

class TrackList {
private:
    TrackListNode* head;
    TrackListNode* tail;
    int count;

public:
    TrackList() {
        // Two links per node let us walk in both directions in O(1) per step.
        head = NULL;
        tail = NULL;
        count = 0;
    }

    ~TrackList() {
        while (!isEmpty()) {
            deleteEnd();
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertEnd(string value) {
        TrackListNode* fresh = new TrackListNode(value);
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
        TrackListNode* fresh = new TrackListNode(value);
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
        TrackListNode* old = tail;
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
        TrackListNode* walk = head;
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
        TrackListNode* walk = head;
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
        TrackListNode* walk = tail;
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
    TrackList list;

    list.insertEnd("intro");
    list.insertEnd("verse");
    list.insertFront("chorus");
    list.insertEnd("outro");
    list.displayForward();
    list.displayBackward();

    list.deleteEnd();
    list.deleteValue("verse");
    list.displayForward();
    list.displayBackward();
    cout << "Size: " << list.size() << endl;

    list.deleteValue("ZZZ");

    system("pause");
    return 0;
}
