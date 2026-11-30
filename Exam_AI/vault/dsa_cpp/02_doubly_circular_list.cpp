// KEYWORDS: doubly linked list circular linked list prev next insert delete reverse forward backward
#include <iostream>
#include <string>

class DoubleNode {
public:
    int data;
    DoubleNode* prev;
    DoubleNode* next;
    DoubleNode(int value) {
        data = value;
        prev = NULL;
        next = NULL;
    }
};

class DoublyLinkedList {
private:
    DoubleNode* head;
    DoubleNode* tail;
    int count;

public:
    DoublyLinkedList() {
        head = NULL;
        tail = NULL;
        count = 0;
    }

    ~DoublyLinkedList() {
        clear();
    }

    void clear() {
        DoubleNode* current = head;
        while (current != NULL) {
            DoubleNode* nextNode = current->next;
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

    void insertHead(int value) {
        DoubleNode* newNode = new DoubleNode(value);
        newNode->next = head;
        if (head != NULL) {
            head->prev = newNode;
        } else {
            tail = newNode;
        }
        head = newNode;
        count++;
    }

    void insertTail(int value) {
        DoubleNode* newNode = new DoubleNode(value);
        newNode->prev = tail;
        if (tail != NULL) {
            tail->next = newNode;
        } else {
            head = newNode;
        }
        tail = newNode;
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
        DoubleNode* current = head;
        for (int i = 1; i < position - 1; i++) {
            current = current->next;
        }
        DoubleNode* newNode = new DoubleNode(value);
        newNode->next = current->next;
        newNode->prev = current;
        if (current->next != NULL) {
            current->next->prev = newNode;
        }
        current->next = newNode;
        count++;
        return true;
    }

    bool deleteValue(int value) {
        DoubleNode* current = head;
        while (current != NULL && current->data != value) {
            current = current->next;
        }
        if (current == NULL) {
            return false;
        }
        if (current->prev != NULL) {
            current->prev->next = current->next;
        } else {
            head = current->next;
        }
        if (current->next != NULL) {
            current->next->prev = current->prev;
        } else {
            tail = current->prev;
        }
        delete current;
        count--;
        return true;
    }

    bool deletePosition(int position) {
        if (position < 1 || position > count) {
            return false;
        }
        DoubleNode* current = head;
        for (int i = 1; i < position; i++) {
            current = current->next;
        }
        if (current->prev != NULL) {
            current->prev->next = current->next;
        } else {
            head = current->next;
        }
        if (current->next != NULL) {
            current->next->prev = current->prev;
        } else {
            tail = current->prev;
        }
        delete current;
        count--;
        return true;
    }

    void reverse() {
        if (head == NULL) {
            return;
        }
        DoubleNode* oldHead = head;
        DoubleNode* current = head;
        while (current != NULL) {
            DoubleNode* nextNode = current->next;
            current->next = current->prev;
            current->prev = nextNode;
            current = nextNode;
        }
        head = tail;
        tail = oldHead;
    }

    void displayForward() const {
        if (head == NULL) {
            std::cout << "List is empty." << std::endl;
            return;
        }
        DoubleNode* current = head;
        std::cout << "Forward: NULL";
        while (current != NULL) {
            std::cout << " <-> " << current->data;
            current = current->next;
        }
        std::cout << " <-> NULL" << std::endl;
    }

    void displayBackward() const {
        if (tail == NULL) {
            std::cout << "List is empty." << std::endl;
            return;
        }
        DoubleNode* current = tail;
        std::cout << "Backward: NULL";
        while (current != NULL) {
            std::cout << " <-> " << current->data;
            current = current->prev;
        }
        std::cout << " <-> NULL" << std::endl;
    }
};

class CircularLinkedList {
private:
    DoubleNode* head;
    int count;

public:
    CircularLinkedList() {
        head = NULL;
        count = 0;
    }

    ~CircularLinkedList() {
        clear();
    }

    void clear() {
        if (head == NULL) {
            return;
        }
        DoubleNode* current = head->next;
        while (current != head) {
            DoubleNode* nextNode = current->next;
            delete current;
            current = nextNode;
        }
        delete head;
        head = NULL;
        count = 0;
    }

    bool isEmpty() const {
        return head == NULL;
    }

    int size() const {
        return count;
    }

    void insertHead(int value) {
        DoubleNode* newNode = new DoubleNode(value);
        if (head == NULL) {
            head = newNode;
            head->next = head;
            head->prev = head;
        } else {
            DoubleNode* tailNode = head->prev;
            newNode->next = head;
            newNode->prev = tailNode;
            tailNode->next = newNode;
            head->prev = newNode;
            head = newNode;
        }
        count++;
    }

    void insertTail(int value) {
        DoubleNode* newNode = new DoubleNode(value);
        if (head == NULL) {
            head = newNode;
            head->next = head;
            head->prev = head;
        } else {
            DoubleNode* tailNode = head->prev;
            newNode->next = head;
            newNode->prev = tailNode;
            tailNode->next = newNode;
            head->prev = newNode;
        }
        count++;
    }

    bool deleteValue(int value) {
        if (head == NULL) {
            return false;
        }
        DoubleNode* current = head;
        do {
            if (current->data == value) {
                if (count == 1) {
                    delete current;
                    head = NULL;
                    count = 0;
                    return true;
                }
                current->prev->next = current->next;
                current->next->prev = current->prev;
                if (current == head) {
                    head = current->next;
                }
                delete current;
                count--;
                return true;
            }
            current = current->next;
        } while (current != head);
        return false;
    }

    void display() const {
        if (head == NULL) {
            std::cout << "List is empty." << std::endl;
            return;
        }
        DoubleNode* current = head;
        std::cout << "Circular: ";
        do {
            std::cout << current->data << " -> ";
            current = current->next;
        } while (current != head);
        std::cout << "(back to " << head->data << ")" << std::endl;
    }

    void displayBackward() const {
        if (head == NULL) {
            std::cout << "List is empty." << std::endl;
            return;
        }
        DoubleNode* current = head->prev;
        std::cout << "Circular backward: ";
        do {
            std::cout << current->data << " -> ";
            current = current->prev;
        } while (current != head->prev);
        std::cout << "(back to " << head->prev->data << ")" << std::endl;
    }

    void reverse() {
        if (head == NULL || count < 2) {
            return;
        }
        DoubleNode* current = head;
        do {
            DoubleNode* temp = current->next;
            current->next = current->prev;
            current->prev = temp;
            current = temp;
        } while (current != head);
    }

    bool isCircular() const {
        if (head == NULL) {
            return false;
        }
        DoubleNode* current = head->next;
        int steps = 0;
        while (current != NULL && steps <= count) {
            if (current == head) {
                return true;
            }
            current = current->next;
            steps++;
        }
        return false;
    }
};

int main() {
    DoublyLinkedList doubly;
    doubly.insertTail(20);
    doubly.insertTail(30);
    doubly.insertHead(10);
    doubly.insertPosition(2, 15);
    std::cout << "Doubly linked list:" << std::endl;
    doubly.displayForward();
    doubly.displayBackward();
    std::cout << "Size: " << doubly.size() << std::endl;
    doubly.deleteValue(30);
    doubly.insertTail(40);
    std::cout << "After delete 30 and insert 40:" << std::endl;
    doubly.displayForward();
    doubly.reverse();
    std::cout << "After reverse:" << std::endl;
    doubly.displayForward();
    doubly.displayBackward();

    CircularLinkedList circular;
    circular.insertTail(1);
    circular.insertTail(2);
    circular.insertTail(3);
    circular.insertHead(0);
    std::cout << "\nCircular linked list:" << std::endl;
    circular.display();
    circular.displayBackward();
    std::cout << "Is circular: " << (circular.isCircular() ? "YES" : "NO") << std::endl;
    circular.deleteValue(2);
    std::cout << "After delete 2:" << std::endl;
    circular.display();
    circular.reverse();
    std::cout << "After reverse:" << std::endl;
    circular.display();

    system("pause");
    return 0;
}
