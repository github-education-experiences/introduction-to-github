// KEYWORDS: linked list loop cycle detection middle node reverse floyd tortoise hare middle node merge sorted lists remove duplicates nth from end
#include <iostream>
#include <string>

struct Node {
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
        Node* current = head;
        while (current != NULL) {
            Node* next = current->next;
            delete current;
            current = next;
        }
    }

    void append(int value) {
        Node* node = new Node(value);
        if (head == NULL) {
            head = node;
            return;
        }
        Node* current = head;
        while (current->next != NULL) {
            current = current->next;
        }
        current->next = node;
    }

    void display(std::string label) const {
        std::cout << label << ": ";
        Node* current = head;
        while (current != NULL) {
            std::cout << current->data;
            if (current->next != NULL) {
                std::cout << " -> ";
            }
            current = current->next;
        }
        std::cout << std::endl;
    }

    void reverse() {
        Node* previous = NULL;
        Node* current = head;
        while (current != NULL) {
            Node* next = current->next;
            current->next = previous;
            previous = current;
            current = next;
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

    int findMiddle() const {
        Node* slow = head;
        Node* fast = head;
        while (fast != NULL && fast->next != NULL) {
            slow = slow->next;
            fast = fast->next->next;
        }
        if (slow == NULL) {
            return -1;
        }
        return slow->data;
    }

    void removeDuplicates() {
        Node* current = head;
        while (current != NULL) {
            Node* runner = current;
            while (runner->next != NULL) {
                if (runner->next->data == current->data) {
                    Node* duplicate = runner->next;
                    runner->next = duplicate->next;
                    delete duplicate;
                } else {
                    runner = runner->next;
                }
            }
            current = current->next;
        }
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
        if (slow == NULL) {
            return -1;
        }
        return slow->data;
    }

    Node* getHead() const {
        return head;
    }

    void setHead(Node* node) {
        head = node;
    }

    void createCycle(int position) {
        if (head == NULL) {
            return;
        }
        Node* joinPoint = NULL;
        Node* current = head;
        int index = 0;
        while (current->next != NULL) {
            if (index == position) {
                joinPoint = current;
            }
            current = current->next;
            index++;
        }
        current->next = joinPoint;
    }
};

Node* mergeSorted(Node* first, Node* second) {
    Node dummy(0);
    Node* tail = &dummy;
    while (first != NULL && second != NULL) {
        if (first->data <= second->data) {
            tail->next = first;
            first = first->next;
        } else {
            tail->next = second;
            second = second->next;
        }
        tail = tail->next;
    }
    tail->next = (first != NULL) ? first : second;
    return dummy.next;
}

int main() {
    List list;
    for (int i = 1; i <= 6; i++) {
        list.append(i);
    }
    list.display("Original      ");

    std::cout << "Middle node   : " << list.findMiddle() << std::endl;
    std::cout << "2nd from end  : " << list.nthFromEnd(2) << std::endl;
    std::cout << "Has cycle     : " << (list.hasCycle() ? "yes" : "no") << std::endl;

    list.reverse();
    list.display("Reversed      ");

    List duplicates;
    int values[7] = {1, 2, 2, 3, 3, 3, 4};
    for (int i = 0; i < 7; i++) {
        duplicates.append(values[i]);
    }
    duplicates.display("With dupes    ");
    duplicates.removeDuplicates();
    duplicates.display("After cleanup ");

    std::cout << std::endl;
    List first;
    List second;
    int firstValues[4] = {1, 4, 7, 10};
    int secondValues[4] = {2, 3, 8, 9};
    for (int i = 0; i < 4; i++) {
        first.append(firstValues[i]);
        second.append(secondValues[i]);
    }
    first.display("List one      ");
    second.display("List two      ");
    Node* merged = mergeSorted(first.getHead(), second.getHead());
    std::cout << "Merged        : ";
    Node* current = merged;
    while (current != NULL) {
        std::cout << current->data;
        if (current->next != NULL) {
            std::cout << " -> ";
        }
        current = current->next;
    }
    std::cout << std::endl;
    first.setHead(merged);

    std::cout << std::endl;
    List cyclic;
    for (int i = 1; i <= 5; i++) {
        cyclic.append(i);
    }
    cyclic.createCycle(1);
    std::cout << "Cyclic list cycle check: "
              << (cyclic.hasCycle() ? "cycle found" : "no cycle") << std::endl;
    cyclic.setHead(NULL);

    system("pause");
    return 0;
}
