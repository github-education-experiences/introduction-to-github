// KEYWORDS: linked list merge two sorted lists sort list remove duplicates find middle nth from end node count rotate pairwise swap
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

class List {
private:
    Node* head;

public:
    List() {
        head = NULL;
    }

    ~List() {
        while (head != NULL) {
            Node* target = head;
            head = head->next;
            delete target;
        }
    }

    void append(int value) {
        Node* newNode = new Node(value);
        if (head == NULL) {
            head = newNode;
            return;
        }
        Node* current = head;
        while (current->next != NULL) {
            current = current->next;
        }
        current->next = newNode;
    }

    Node* getHead() const {
        return head;
    }

    int count() const {
        int total = 0;
        Node* current = head;
        while (current != NULL) {
            total++;
            current = current->next;
        }
        return total;
    }

    Node* middle() const {
        Node* slow = head;
        Node* fast = head;
        while (fast != NULL && fast->next != NULL) {
            slow = slow->next;
            fast = fast->next->next;
        }
        return slow;
    }

    int nthFromEnd(int position) const {
        Node* fast = head;
        Node* slow = head;
        for (int i = 0; i < position; i++) {
            if (fast == NULL) {
                return -1;
            }
            fast = fast->next;
        }
        while (fast != NULL) {
            slow = slow->next;
            fast = fast->next;
        }
        return (slow == NULL) ? -1 : slow->data;
    }

    void removeDuplicatesSorted() {
        Node* current = head;
        while (current != NULL && current->next != NULL) {
            if (current->data == current->next->data) {
                Node* duplicate = current->next;
                current->next = duplicate->next;
                delete duplicate;
            } else {
                current = current->next;
            }
        }
    }

    void sortList() {
        for (Node* outer = head; outer != NULL; outer = outer->next) {
            for (Node* inner = outer->next; inner != NULL; inner = inner->next) {
                if (outer->data > inner->data) {
                    int temp = outer->data;
                    outer->data = inner->data;
                    inner->data = temp;
                }
            }
        }
    }

    void reverse() {
        Node* previous = NULL;
        Node* current = head;
        while (current != NULL) {
            Node* nextNode = current->next;
            current->next = previous;
            previous = current;
            current = nextNode;
        }
        head = previous;
    }

    void pairwiseSwap() {
        Node* current = head;
        while (current != NULL && current->next != NULL) {
            int temp = current->data;
            current->data = current->next->data;
            current->next->data = temp;
            current = current->next->next;
        }
    }

    void rotateLeft(int steps) {
        if (head == NULL) {
            return;
        }
        int total = count();
        steps = steps % total;
        if (steps == 0) {
            return;
        }
        Node* current = head;
        for (int i = 0; i < steps - 1; i++) {
            current = current->next;
        }
        Node* newHead = current->next;
        current->next = NULL;
        Node* tail = newHead;
        while (tail->next != NULL) {
            tail = tail->next;
        }
        tail->next = head;
        head = newHead;
    }

    void display(std::string label) const {
        std::cout << label << ": ";
        Node* current = head;
        while (current != NULL) {
            std::cout << current->data << " -> ";
            current = current->next;
        }
        std::cout << "NULL" << std::endl;
    }

    static List mergeSorted(const List& first, const List& second) {
        List result;
        Node* a = first.getHead();
        Node* b = second.getHead();
        while (a != NULL && b != NULL) {
            if (a->data <= b->data) {
                result.append(a->data);
                a = a->next;
            } else {
                result.append(b->data);
                b = b->next;
            }
        }
        while (a != NULL) {
            result.append(a->data);
            a = a->next;
        }
        while (b != NULL) {
            result.append(b->data);
            b = b->next;
        }
        return result;
    }
};

int main() {
    List list;
    int values[8] = {3, 3, 5, 7, 7, 9, 11, 11};
    for (int i = 0; i < 8; i++) {
        list.append(values[i]);
    }
    list.display("List");

    std::cout << "Nodes: " << list.count() << std::endl;
    std::cout << "Middle: " << list.middle()->data << std::endl;
    std::cout << "2nd from end: " << list.nthFromEnd(2) << std::endl;

    list.removeDuplicatesSorted();
    list.display("After removing duplicates");

    list.reverse();
    list.display("After reverse");

    list.sortList();
    list.display("After sort");

    list.pairwiseSwap();
    list.display("After pairwise swap");

    list.rotateLeft(2);
    list.display("After rotate left by 2");

    List first;
    first.append(1);
    first.append(4);
    first.append(9);
    List second;
    second.append(2);
    second.append(3);
    second.append(12);
    List merged = List::mergeSorted(first, second);
    merged.display("Merged sorted lists");

    system("pause");
    return 0;
}
