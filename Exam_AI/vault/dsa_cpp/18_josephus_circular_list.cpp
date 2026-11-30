// KEYWORDS: josephus problem circular singly linked list elimination counting game winner simulation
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

class CircularList {
private:
    Node* head;
    Node* tail;
    int count;

public:
    CircularList() {
        head = NULL;
        tail = NULL;
        count = 0;
    }

    ~CircularList() {
        clear();
    }

    void clear() {
        if (head == NULL) {
            return;
        }
        Node* current = head->next;
        while (current != head) {
            Node* nextNode = current->next;
            delete current;
            current = nextNode;
        }
        delete head;
        head = NULL;
        tail = NULL;
        count = 0;
    }

    int size() const {
        return count;
    }

    void append(int value) {
        Node* newNode = new Node(value);
        if (head == NULL) {
            head = newNode;
            tail = newNode;
            newNode->next = newNode;
        } else {
            tail->next = newNode;
            newNode->next = head;
            tail = newNode;
        }
        count++;
    }

    void display() const {
        if (head == NULL) {
            std::cout << "(empty)" << std::endl;
            return;
        }
        Node* current = head;
        do {
            std::cout << current->data << " ";
            current = current->next;
        } while (current != head);
        std::cout << std::endl;
    }

    int josephus(int step) {
        if (head == NULL) {
            return -1;
        }
        Node* current = head;
        Node* previous = tail;
        while (count > 1) {
            for (int i = 1; i < step; i++) {
                previous = current;
                current = current->next;
            }
            std::cout << "eliminated: " << current->data << std::endl;
            previous->next = current->next;
            if (current == head) {
                head = current->next;
            }
            if (current == tail) {
                tail = previous;
            }
            delete current;
            count--;
            current = previous->next;
        }
        head = previous;
        tail = previous;
        previous->next = previous;
        return previous->data;
    }
};

int main() {
    CircularList list;
    for (int i = 1; i <= 7; i++) {
        list.append(i);
    }
    std::cout << "People in circle: ";
    list.display();
    std::cout << "Counting step: 3" << std::endl;

    int winner = list.josephus(3);
    std::cout << "Survivor: " << winner << std::endl;

    CircularList second;
    for (int i = 1; i <= 10; i++) {
        second.append(i);
    }
    std::cout << std::endl << "Second game with 10 people, step 4:" << std::endl;
    std::cout << "Survivor: " << second.josephus(4) << std::endl;

    system("pause");
    return 0;
}
