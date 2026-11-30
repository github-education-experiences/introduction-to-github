// KEYWORDS: singly linked list node head tail insert delete reverse cycle detection merge display
#include <iostream>
#include <string>

class Node {
public:
    int data;
    Node* next;
    Node(int value) {
        data = value;
        next = NULL;
    }
};

class LinkedList {
private:
    Node* head;
    Node* tail;
    int count;

public:
    LinkedList() {
        head = NULL;
        tail = NULL;
        count = 0;
    }

    ~LinkedList() {
        clear();
    }

    void clear() {
        Node* current = head;
        while (current != NULL) {
            Node* nextNode = current->next;
            delete current;
            current = nextNode;
        }
        head = NULL;
        tail = NULL;
        count = 0;
    }

    bool isEmpty() const {
        return head == NULL;
    }

    int size() const {
        return count;
    }

    Node* getHead() const {
        return head;
    }

    void insertHead(int value) {
        Node* newNode = new Node(value);
        newNode->next = head;
        head = newNode;
        if (tail == NULL) {
            tail = newNode;
        }
        count++;
    }

    void insertTail(int value) {
        Node* newNode = new Node(value);
        if (head == NULL) {
            head = newNode;
            tail = newNode;
        } else {
            tail->next = newNode;
            tail = newNode;
        }
        count++;
    }

    bool insertPosition(int position, int value) {
        if (position < 1 || position > count + 1) {
            return false;
        }
        if (position == 1) {
            insertHead(value);
            return true;
        }
        if (position == count + 1) {
            insertTail(value);
            return true;
        }
        Node* previous = head;
        for (int i = 1; i < position - 1; i++) {
            previous = previous->next;
        }
        Node* newNode = new Node(value);
        newNode->next = previous->next;
        previous->next = newNode;
        count++;
        return true;
    }

    bool deleteValue(int value) {
        if (head == NULL) {
            return false;
        }
        if (head->data == value) {
            Node* target = head;
            head = head->next;
            if (head == NULL) {
                tail = NULL;
            }
            delete target;
            count--;
            return true;
        }
        Node* previous = head;
        while (previous->next != NULL && previous->next->data != value) {
            previous = previous->next;
        }
        if (previous->next == NULL) {
            return false;
        }
        Node* target = previous->next;
        previous->next = target->next;
        if (target == tail) {
            tail = previous;
        }
        delete target;
        count--;
        return true;
    }

    bool deletePosition(int position) {
        if (position < 1 || position > count) {
            return false;
        }
        if (position == 1) {
            Node* target = head;
            head = head->next;
            if (head == NULL) {
                tail = NULL;
            }
            delete target;
            count--;
            return true;
        }
        Node* previous = head;
        for (int i = 1; i < position - 1; i++) {
            previous = previous->next;
        }
        Node* target = previous->next;
        previous->next = target->next;
        if (target == tail) {
            tail = previous;
        }
        delete target;
        count--;
        return true;
    }

    void reverse() {
        Node* previous = NULL;
        Node* current = head;
        tail = head;
        while (current != NULL) {
            Node* nextNode = current->next;
            current->next = previous;
            previous = current;
            current = nextNode;
        }
        head = previous;
    }

    bool hasCycle() const {
        Node* slow = head;
        Node* fast = head;
        while (fast != NULL && fast->next != NULL) {
            slow = slow->next;
            fast = fast->next->next;
            if (slow == fast) {
                return true;
            }
        }
        return false;
    }

    Node* findCycleStart() {
        Node* slow = head;
        Node* fast = head;
        bool found = false;
        while (fast != NULL && fast->next != NULL) {
            slow = slow->next;
            fast = fast->next->next;
            if (slow == fast) {
                found = true;
                break;
            }
        }
        if (!found) {
            return NULL;
        }
        slow = head;
        while (slow != fast) {
            slow = slow->next;
            fast = fast->next;
        }
        return slow;
    }

    int cycleLength() {
        Node* meeting = findCycleStart();
        if (meeting == NULL) {
            return 0;
        }
        int length = 1;
        Node* current = meeting->next;
        while (current != meeting) {
            current = current->next;
            length++;
        }
        return length;
    }

    void makeCycle(int position) {
        if (position < 1 || position > count) {
            return;
        }
        Node* target = head;
        for (int i = 1; i < position; i++) {
            target = target->next;
        }
        tail->next = target;
    }

    void removeCycle() {
        Node* start = findCycleStart();
        if (start == NULL) {
            return;
        }
        Node* current = start;
        while (current->next != start) {
            current = current->next;
        }
        current->next = NULL;
        tail = current;
    }

    void display() const {
        if (head == NULL) {
            std::cout << "List is empty." << std::endl;
            return;
        }
        Node* current = head;
        std::cout << "HEAD -> ";
        while (current != NULL) {
            std::cout << current->data << " -> ";
            current = current->next;
        }
        std::cout << "NULL" << std::endl;
    }

    static LinkedList mergeSorted(const LinkedList& first, const LinkedList& second) {
        LinkedList result;
        Node* a = first.getHead();
        Node* b = second.getHead();
        while (a != NULL && b != NULL) {
            if (a->data <= b->data) {
                result.insertTail(a->data);
                a = a->next;
            } else {
                result.insertTail(b->data);
                b = b->next;
            }
        }
        while (a != NULL) {
            result.insertTail(a->data);
            a = a->next;
        }
        while (b != NULL) {
            result.insertTail(b->data);
            b = b->next;
        }
        return result;
    }
};

int main() {
    LinkedList list;
    list.insertTail(10);
    list.insertTail(20);
    list.insertHead(5);
    list.insertPosition(2, 7);
    std::cout << "Original list: ";
    list.display();
    std::cout << "Size: " << list.size() << std::endl;

    list.deleteValue(7);
    list.deletePosition(1);
    std::cout << "After deletions: ";
    list.display();

    list.reverse();
    std::cout << "After reverse: ";
    list.display();

    list.makeCycle(2);
    std::cout << "Cycle present: " << (list.hasCycle() ? "YES" : "NO") << std::endl;
    std::cout << "Cycle length: " << list.cycleLength() << std::endl;
    list.removeCycle();
    std::cout << "Cycle present after removal: " << (list.hasCycle() ? "YES" : "NO") << std::endl;

    LinkedList first;
    first.insertTail(1);
    first.insertTail(4);
    first.insertTail(9);
    LinkedList second;
    second.insertTail(2);
    second.insertTail(3);
    second.insertTail(12);
    LinkedList merged = LinkedList::mergeSorted(first, second);
    std::cout << "Merged list: ";
    merged.display();

    system("pause");
    return 0;
}
