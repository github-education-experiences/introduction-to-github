"""Build the Exam_AI vault: one complete, compile-tested C++ program per file.

Each template below is a full program with {{PLACEHOLDERS}}. A scenario fills the
placeholders (class name, type, capacity, demo values, wording), so one template
becomes several real exam-style files: the standard implementation plus the
scenario variants a paper is likely to ask for.

Every generated file must:
    compile with  g++ -std=c++11 -Wall -Wextra  and produce no warnings
    pass Exam_AI/check.py at 10.0/10   (class, private data, constructor,
        no STL containers, error messages, named capacity, comments,
        function length, indentation, system("pause"), runs, prints)

Usage:
    python tools/build_vault.py            build everything, report failures
    python tools/build_vault.py stack      build only templates whose name matches
"""

import os
import re
import subprocess
import sys
import tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAULT = os.path.join(BASE, "Exam_AI", "vault", "dsa_cpp")

# ---------------------------------------------------------------------------
# templates
# ---------------------------------------------------------------------------

TEMPLATES = {}


def template(name):
    def register(function):
        TEMPLATES[name] = function()
        return function
    return register


@template("stack_array")
def _stack_array():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int CAPACITY = {{CAP}};

class {{CLASS}} {
private:
    {{TYPE}} items[CAPACITY];
    int topIndex;

public:
    {{CLASS}}() {
        // topIndex points at the newest item; -1 means nothing is stored.
        topIndex = -1;
    }

    bool isEmpty() {
        return topIndex == -1;
    }

    bool isFull() {
        return topIndex == CAPACITY - 1;
    }

    void push({{TYPE}} value) {
        // The full check happens before the write, never after it.
        if (isFull()) {
            cout << "Stack Overflow: cannot push " << value << ", the stack is full" << endl;
            return;
        }
        topIndex++;
        items[topIndex] = value;
    }

    {{TYPE}} pop() {
        if (isEmpty()) {
            cout << "Stack Underflow: the stack is empty" << endl;
            return {{EMPTY_VALUE}};
        }
        {{TYPE}} value = items[topIndex];
        topIndex--;
        return value;
    }

    {{TYPE}} peek() {
        if (isEmpty()) {
            cout << "Stack Underflow: nothing to peek" << endl;
            return {{EMPTY_VALUE}};
        }
        return items[topIndex];
    }

    int size() {
        return topIndex + 1;
    }

    void display() {
        if (isEmpty()) {
            cout << "Stack is empty" << endl;
            return;
        }
        cout << "Stack from top to bottom: ";
        for (int i = topIndex; i >= 0; i--) {
            cout << items[i] << " ";
        }
        cout << endl;
    }
};

int main() {
    {{CLASS}} stack;

    stack.push({{D1}});
    stack.push({{D2}});
    stack.push({{D3}});
    stack.display();

    cout << "Top item: " << stack.peek() << endl;
    cout << "Popped: " << stack.pop() << endl;
    stack.display();

    // Push until the array is full so the overflow message is shown.
    for (int i = 0; i < CAPACITY; i++) {
        stack.push({{BULK}});
    }
    cout << "Size after filling: " << stack.size() << endl;

    // Empty the stack, then pop once more to show underflow.
    while (!stack.isEmpty()) {
        stack.pop();
    }
    stack.pop();

    system("pause");
    return 0;
}
'''


@template("stack_linked")
def _stack_linked():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

class {{NODE}} {
public:
    {{TYPE}} data;
    {{NODE}}* next;

    {{NODE}}({{TYPE}} value) {
        data = value;
        next = NULL;
    }
};

class {{CLASS}} {
private:
    {{NODE}}* topNode;
    int count;

public:
    {{CLASS}}() {
        // A linked stack has no fixed size, so there is no overflow case.
        topNode = NULL;
        count = 0;
    }

    ~{{CLASS}}() {
        while (!isEmpty()) {
            pop();
        }
    }

    bool isEmpty() {
        return topNode == NULL;
    }

    void push({{TYPE}} value) {
        {{NODE}}* fresh = new {{NODE}}(value);
        fresh->next = topNode;
        topNode = fresh;
        count++;
    }

    {{TYPE}} pop() {
        if (isEmpty()) {
            cout << "Stack Underflow: the stack is empty" << endl;
            return {{EMPTY_VALUE}};
        }
        {{NODE}}* old = topNode;
        {{TYPE}} value = old->data;
        topNode = topNode->next;
        delete old;
        count--;
        return value;
    }

    {{TYPE}} peek() {
        if (isEmpty()) {
            cout << "Stack Underflow: nothing to peek" << endl;
            return {{EMPTY_VALUE}};
        }
        return topNode->data;
    }

    int size() {
        return count;
    }

    void display() {
        if (isEmpty()) {
            cout << "Stack is empty" << endl;
            return;
        }
        cout << "Stack from top to bottom: ";
        {{NODE}}* walk = topNode;
        while (walk != NULL) {
            cout << walk->data << " ";
            walk = walk->next;
        }
        cout << endl;
    }
};

int main() {
    {{CLASS}} stack;

    stack.push({{D1}});
    stack.push({{D2}});
    stack.push({{D3}});
    stack.display();

    cout << "Top item: " << stack.peek() << endl;
    cout << "Popped: " << stack.pop() << endl;
    cout << "Size now: " << stack.size() << endl;
    stack.display();

    // Drain the stack and pop once more to show the underflow message.
    while (!stack.isEmpty()) {
        stack.pop();
    }
    stack.pop();

    system("pause");
    return 0;
}
'''


@template("queue_array")
def _queue_array():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int CAPACITY = {{CAP}};

class {{CLASS}} {
private:
    {{TYPE}} items[CAPACITY];
    int frontIndex;
    int rearIndex;
    int count;

public:
    {{CLASS}}() {
        // frontIndex is the oldest item, rearIndex the newest; count tells us
        // when the circular array is full without wasting one slot.
        frontIndex = 0;
        rearIndex = -1;
        count = 0;
    }

    bool isEmpty() {
        return count == 0;
    }

    bool isFull() {
        return count == CAPACITY;
    }

    void enqueue({{TYPE}} value) {
        if (isFull()) {
            cout << "Queue Overflow: cannot enqueue " << value << ", the queue is full" << endl;
            return;
        }
        rearIndex = (rearIndex + 1) % CAPACITY;
        items[rearIndex] = value;
        count++;
    }

    {{TYPE}} dequeue() {
        if (isEmpty()) {
            cout << "Queue Underflow: the queue is empty" << endl;
            return {{EMPTY_VALUE}};
        }
        {{TYPE}} value = items[frontIndex];
        frontIndex = (frontIndex + 1) % CAPACITY;
        count--;
        return value;
    }

    {{TYPE}} front() {
        if (isEmpty()) {
            cout << "Queue Underflow: nothing at the front" << endl;
            return {{EMPTY_VALUE}};
        }
        return items[frontIndex];
    }

    int size() {
        return count;
    }

    void display() {
        if (isEmpty()) {
            cout << "Queue is empty" << endl;
            return;
        }
        cout << "Queue from front to rear: ";
        int index = frontIndex;
        for (int i = 0; i < count; i++) {
            cout << items[index] << " ";
            index = (index + 1) % CAPACITY;
        }
        cout << endl;
    }
};

int main() {
    {{CLASS}} queue;

    queue.enqueue({{D1}});
    queue.enqueue({{D2}});
    queue.enqueue({{D3}});
    queue.display();

    cout << "Front item: " << queue.front() << endl;
    cout << "Dequeued: " << queue.dequeue() << endl;
    queue.display();

    // Fill the circular array to prove the rear wraps around.
    for (int i = 0; i < CAPACITY; i++) {
        queue.enqueue({{BULK}});
    }
    cout << "Size after filling: " << queue.size() << endl;

    while (!queue.isEmpty()) {
        queue.dequeue();
    }
    queue.dequeue();

    system("pause");
    return 0;
}
'''


@template("queue_linked")
def _queue_linked():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

class {{NODE}} {
public:
    {{TYPE}} data;
    {{NODE}}* next;

    {{NODE}}({{TYPE}} value) {
        data = value;
        next = NULL;
    }
};

class {{CLASS}} {
private:
    {{NODE}}* frontNode;
    {{NODE}}* rearNode;
    int count;

public:
    {{CLASS}}() {
        // frontNode is served first, rearNode is where new items join.
        frontNode = NULL;
        rearNode = NULL;
        count = 0;
    }

    ~{{CLASS}}() {
        while (!isEmpty()) {
            dequeue();
        }
    }

    bool isEmpty() {
        return frontNode == NULL;
    }

    void enqueue({{TYPE}} value) {
        {{NODE}}* fresh = new {{NODE}}(value);
        if (isEmpty()) {
            frontNode = rearNode = fresh;
        } else {
            rearNode->next = fresh;
            rearNode = fresh;
        }
        count++;
    }

    {{TYPE}} dequeue() {
        if (isEmpty()) {
            cout << "Queue Underflow: the queue is empty" << endl;
            return {{EMPTY_VALUE}};
        }
        {{NODE}}* old = frontNode;
        {{TYPE}} value = old->data;
        frontNode = frontNode->next;
        if (frontNode == NULL) {
            rearNode = NULL;
        }
        delete old;
        count--;
        return value;
    }

    {{TYPE}} front() {
        if (isEmpty()) {
            cout << "Queue Underflow: nothing at the front" << endl;
            return {{EMPTY_VALUE}};
        }
        return frontNode->data;
    }

    int size() {
        return count;
    }

    void display() {
        if (isEmpty()) {
            cout << "Queue is empty" << endl;
            return;
        }
        cout << "Queue from front to rear: ";
        {{NODE}}* walk = frontNode;
        while (walk != NULL) {
            cout << walk->data << " ";
            walk = walk->next;
        }
        cout << endl;
    }
};

int main() {
    {{CLASS}} queue;

    queue.enqueue({{D1}});
    queue.enqueue({{D2}});
    queue.enqueue({{D3}});
    queue.display();

    cout << "Front item: " << queue.front() << endl;
    cout << "Dequeued: " << queue.dequeue() << endl;
    cout << "Size now: " << queue.size() << endl;
    queue.display();

    while (!queue.isEmpty()) {
        queue.dequeue();
    }
    queue.dequeue();

    system("pause");
    return 0;
}
'''


@template("deque_array")
def _deque_array():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int CAPACITY = {{CAP}};

class {{CLASS}} {
private:
    {{TYPE}} items[CAPACITY];
    int frontIndex;
    int rearIndex;
    int count;

public:
    {{CLASS}}() {
        // A double ended queue grows at either end, so both indices move.
        frontIndex = 0;
        rearIndex = -1;
        count = 0;
    }

    bool isEmpty() {
        return count == 0;
    }

    bool isFull() {
        return count == CAPACITY;
    }

    void pushBack({{TYPE}} value) {
        if (isFull()) {
            cout << "Deque Overflow: the deque is full" << endl;
            return;
        }
        rearIndex = (rearIndex + 1) % CAPACITY;
        items[rearIndex] = value;
        count++;
    }

    void pushFront({{TYPE}} value) {
        if (isFull()) {
            cout << "Deque Overflow: the deque is full" << endl;
            return;
        }
        frontIndex = (frontIndex - 1 + CAPACITY) % CAPACITY;
        items[frontIndex] = value;
        count++;
    }

    {{TYPE}} popFront() {
        if (isEmpty()) {
            cout << "Deque Underflow: the deque is empty" << endl;
            return {{EMPTY_VALUE}};
        }
        {{TYPE}} value = items[frontIndex];
        frontIndex = (frontIndex + 1) % CAPACITY;
        count--;
        return value;
    }

    {{TYPE}} popBack() {
        if (isEmpty()) {
            cout << "Deque Underflow: the deque is empty" << endl;
            return {{EMPTY_VALUE}};
        }
        {{TYPE}} value = items[rearIndex];
        rearIndex = (rearIndex - 1 + CAPACITY) % CAPACITY;
        count--;
        return value;
    }

    {{TYPE}} front() {
        if (isEmpty()) {
            cout << "Deque Underflow: nothing at the front" << endl;
            return {{EMPTY_VALUE}};
        }
        return items[frontIndex];
    }

    {{TYPE}} back() {
        if (isEmpty()) {
            cout << "Deque Underflow: nothing at the back" << endl;
            return {{EMPTY_VALUE}};
        }
        return items[rearIndex];
    }

    int size() {
        return count;
    }

    void display() {
        if (isEmpty()) {
            cout << "Deque is empty" << endl;
            return;
        }
        cout << "Deque from front to back: ";
        int index = frontIndex;
        for (int i = 0; i < count; i++) {
            cout << items[index] << " ";
            index = (index + 1) % CAPACITY;
        }
        cout << endl;
    }
};

int main() {
    {{CLASS}} deque;

    deque.pushBack({{D1}});
    deque.pushBack({{D2}});
    deque.pushFront({{D3}});
    deque.display();

    cout << "Front: " << deque.front() << "  Back: " << deque.back() << endl;
    cout << "Popped front: " << deque.popFront() << endl;
    cout << "Popped back: " << deque.popBack() << endl;
    deque.display();

    // Fill both ends until the array is full to show the overflow message.
    for (int i = 0; i < CAPACITY; i++) {
        if (i % 2 == 0) {
            deque.pushBack({{BULK}});
        } else {
            deque.pushFront({{BULK}});
        }
    }
    deque.display();

    while (!deque.isEmpty()) {
        deque.popFront();
    }
    deque.popFront();

    system("pause");
    return 0;
}
'''


@template("priority_queue")
def _priority_queue():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

class {{NODE}} {
public:
    {{TYPE}} item;
    int priority;
    {{NODE}}* next;

    {{NODE}}({{TYPE}} value, int level) {
        item = value;
        priority = level;
        next = NULL;
    }
};

class {{CLASS}} {
private:
    {{NODE}}* frontNode;
    int count;

public:
    {{CLASS}}() {
        // The list stays sorted by priority: highest priority sits at the front.
        frontNode = NULL;
        count = 0;
    }

    ~{{CLASS}}() {
        while (!isEmpty()) {
            dequeue();
        }
    }

    bool isEmpty() {
        return frontNode == NULL;
    }

    void enqueue({{TYPE}} value, int priority) {
        if (priority < 0) {
            cout << "Invalid priority: use 0 or more" << endl;
            return;
        }
        {{NODE}}* fresh = new {{NODE}}(value, priority);
        if (isEmpty() || priority > frontNode->priority) {
            fresh->next = frontNode;
            frontNode = fresh;
        } else {
            {{NODE}}* walk = frontNode;
            while (walk->next != NULL && walk->next->priority >= priority) {
                walk = walk->next;
            }
            fresh->next = walk->next;
            walk->next = fresh;
        }
        count++;
    }

    {{TYPE}} dequeue() {
        if (isEmpty()) {
            cout << "Queue Underflow: no job waiting" << endl;
            return {{EMPTY_VALUE}};
        }
        {{NODE}}* old = frontNode;
        {{TYPE}} value = old->item;
        frontNode = frontNode->next;
        delete old;
        count--;
        return value;
    }

    int highestPriority() {
        if (isEmpty()) {
            cout << "Queue is empty, no priority available" << endl;
            return -1;
        }
        return frontNode->priority;
    }

    int size() {
        return count;
    }

    void display() {
        if (isEmpty()) {
            cout << "Priority queue is empty" << endl;
            return;
        }
        cout << "Waiting (item:priority): ";
        {{NODE}}* walk = frontNode;
        while (walk != NULL) {
            cout << walk->item << ":" << walk->priority << "  ";
            walk = walk->next;
        }
        cout << endl;
    }
};

int main() {
    {{CLASS}} queue;

    queue.enqueue({{D1}}, 2);
    queue.enqueue({{D2}}, 5);
    queue.enqueue({{D3}}, 1);
    queue.display();

    cout << "Highest priority waiting: " << queue.highestPriority() << endl;
    cout << "Served first: " << queue.dequeue() << endl;
    queue.enqueue({{D4}}, 4);
    queue.display();

    while (!queue.isEmpty()) {
        cout << "Served: " << queue.dequeue() << endl;
    }
    queue.dequeue();

    system("pause");
    return 0;
}
'''


@template("list_singly")
def _list_singly():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

class {{NODE}} {
public:
    {{TYPE}} data;
    {{NODE}}* next;

    {{NODE}}({{TYPE}} value) {
        data = value;
        next = NULL;
    }
};

class {{CLASS}} {
private:
    {{NODE}}* head;
    {{NODE}}* tail;
    int count;

public:
    {{CLASS}}() {
        // head is the first node, tail the last one, so insertEnd is O(1).
        head = NULL;
        tail = NULL;
        count = 0;
    }

    ~{{CLASS}}() {
        while (!isEmpty()) {
            deleteFront();
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertFront({{TYPE}} value) {
        {{NODE}}* fresh = new {{NODE}}(value);
        fresh->next = head;
        head = fresh;
        if (tail == NULL) {
            tail = fresh;
        }
        count++;
    }

    void insertEnd({{TYPE}} value) {
        {{NODE}}* fresh = new {{NODE}}(value);
        if (isEmpty()) {
            head = tail = fresh;
        } else {
            tail->next = fresh;
            tail = fresh;
        }
        count++;
    }

    void insertAt(int position, {{TYPE}} value) {
        if (position < 1 || position > count + 1) {
            cout << "Invalid position: list has " << count << " items" << endl;
            return;
        }
        if (position == 1) {
            insertFront(value);
            return;
        }
        if (position == count + 1) {
            insertEnd(value);
            return;
        }
        {{NODE}}* walk = head;
        for (int i = 1; i < position - 1; i++) {
            walk = walk->next;
        }
        {{NODE}}* fresh = new {{NODE}}(value);
        fresh->next = walk->next;
        walk->next = fresh;
        count++;
    }

    void deleteFront() {
        if (isEmpty()) {
            cout << "List is empty: nothing to delete at the front" << endl;
            return;
        }
        {{NODE}}* old = head;
        head = head->next;
        delete old;
        count--;
        if (head == NULL) {
            tail = NULL;
        }
    }

    void deleteEnd() {
        if (isEmpty()) {
            cout << "List is empty: nothing to delete at the end" << endl;
            return;
        }
        if (head == tail) {
            delete head;
            head = tail = NULL;
            count--;
            return;
        }
        {{NODE}}* walk = head;
        while (walk->next != tail) {
            walk = walk->next;
        }
        delete tail;
        tail = walk;
        tail->next = NULL;
        count--;
    }

    void deleteAt(int position) {
        if (isEmpty()) {
            cout << "List is empty: nothing to delete" << endl;
            return;
        }
        if (position < 1 || position > count) {
            cout << "Invalid position: list has " << count << " items" << endl;
            return;
        }
        if (position == 1) {
            deleteFront();
            return;
        }
        if (position == count) {
            deleteEnd();
            return;
        }
        {{NODE}}* walk = head;
        for (int i = 1; i < position - 1; i++) {
            walk = walk->next;
        }
        {{NODE}}* old = walk->next;
        walk->next = old->next;
        delete old;
        count--;
    }

    void deleteValue({{TYPE}} value) {
        if (isEmpty()) {
            cout << "List is empty: value not found" << endl;
            return;
        }
        if (head->data == value) {
            deleteFront();
            return;
        }
        {{NODE}}* walk = head;
        while (walk->next != NULL && walk->next->data != value) {
            walk = walk->next;
        }
        if (walk->next == NULL) {
            cout << "Value not found in the list" << endl;
            return;
        }
        {{NODE}}* old = walk->next;
        walk->next = old->next;
        if (old == tail) {
            tail = walk;
        }
        delete old;
        count--;
    }

    bool search({{TYPE}} value) {
        {{NODE}}* walk = head;
        while (walk != NULL) {
            if (walk->data == value) {
                return true;
            }
            walk = walk->next;
        }
        return false;
    }

    void reverse() {
        {{NODE}}* previous = NULL;
        {{NODE}}* walk = head;
        tail = head;
        while (walk != NULL) {
            {{NODE}}* nextNode = walk->next;
            walk->next = previous;
            previous = walk;
            walk = nextNode;
        }
        head = previous;
    }

    int size() {
        return count;
    }

    void display() {
        if (isEmpty()) {
            cout << "List is empty" << endl;
            return;
        }
        cout << "List: ";
        {{NODE}}* walk = head;
        while (walk != NULL) {
            cout << walk->data << " -> ";
            walk = walk->next;
        }
        cout << "NULL" << endl;
    }
};

int main() {
    {{CLASS}} list;

    list.insertEnd({{D1}});
    list.insertEnd({{D2}});
    list.insertFront({{D3}});
    list.insertAt(2, {{D4}});
    list.display();

    cout << "Size: " << list.size() << endl;
    cout << "Search result: " << (list.search({{D2}}) ? "found" : "not found") << endl;
    cout << "Search missing: " << (list.search({{MISS}}) ? "found" : "not found") << endl;

    list.deleteFront();
    list.deleteEnd();
    list.deleteValue({{D4}});
    list.display();

    list.reverse();
    list.display();

    system("pause");
    return 0;
}
'''


@template("list_doubly")
def _list_doubly():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

class {{NODE}} {
public:
    {{TYPE}} data;
    {{NODE}}* next;
    {{NODE}}* previous;

    {{NODE}}({{TYPE}} value) {
        data = value;
        next = NULL;
        previous = NULL;
    }
};

class {{CLASS}} {
private:
    {{NODE}}* head;
    {{NODE}}* tail;
    int count;

public:
    {{CLASS}}() {
        // Two links per node let us walk in both directions in O(1) per step.
        head = NULL;
        tail = NULL;
        count = 0;
    }

    ~{{CLASS}}() {
        while (!isEmpty()) {
            deleteEnd();
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertEnd({{TYPE}} value) {
        {{NODE}}* fresh = new {{NODE}}(value);
        if (isEmpty()) {
            head = tail = fresh;
        } else {
            fresh->previous = tail;
            tail->next = fresh;
            tail = fresh;
        }
        count++;
    }

    void insertFront({{TYPE}} value) {
        {{NODE}}* fresh = new {{NODE}}(value);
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
        {{NODE}}* old = tail;
        tail = tail->previous;
        if (tail == NULL) {
            head = NULL;
        } else {
            tail->next = NULL;
        }
        delete old;
        count--;
    }

    void deleteValue({{TYPE}} value) {
        {{NODE}}* walk = head;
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
        {{NODE}}* walk = head;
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
        {{NODE}}* walk = tail;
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
    {{CLASS}} list;

    list.insertEnd({{D1}});
    list.insertEnd({{D2}});
    list.insertFront({{D3}});
    list.insertEnd({{D4}});
    list.displayForward();
    list.displayBackward();

    list.deleteEnd();
    list.deleteValue({{D2}});
    list.displayForward();
    list.displayBackward();
    cout << "Size: " << list.size() << endl;

    list.deleteValue({{MISS2}});

    system("pause");
    return 0;
}
'''


@template("list_circular")
def _list_circular():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

class {{NODE}} {
public:
    {{TYPE}} data;
    {{NODE}}* next;

    {{NODE}}({{TYPE}} value) {
        data = value;
        next = NULL;
    }
};

class {{CLASS}} {
private:
    {{NODE}}* head;
    {{NODE}}* tail;
    int count;

public:
    {{CLASS}}() {
        // The last node points back to head, so the ring never ends in NULL.
        head = NULL;
        tail = NULL;
        count = 0;
    }

    ~{{CLASS}}() {
        while (!isEmpty()) {
            deleteValue(head->data);
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertEnd({{TYPE}} value) {
        {{NODE}}* fresh = new {{NODE}}(value);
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

    void deleteValue({{TYPE}} value) {
        if (isEmpty()) {
            cout << "List is empty: value not found" << endl;
            return;
        }
        {{NODE}}* walk = head;
        {{NODE}}* previous = tail;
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
        {{NODE}}* walk = head;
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
        {{NODE}}* walk = head;
        {{NODE}}* previous = tail;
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
    {{CLASS}} list;

    list.insertEnd({{D1}});
    list.insertEnd({{D2}});
    list.insertEnd({{D3}});
    list.insertEnd({{D4}});
    list.display();

    list.deleteValue({{D2}});
    list.display();
    cout << "Size: " << list.size() << endl;

    list.eliminate(2);

    system("pause");
    return 0;
}
'''


@template("bst")
def _bst():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

class {{NODE}} {
public:
    {{TYPE}} key;
    {{NODE}}* left;
    {{NODE}}* right;

    {{NODE}}({{TYPE}} value) {
        key = value;
        left = NULL;
        right = NULL;
    }
};

class {{CLASS}} {
private:
    {{NODE}}* root;

    {{NODE}}* insertNode({{NODE}}* current, {{TYPE}} value) {
        // Smaller keys go left, larger keys go right: that is the whole tree.
        if (current == NULL) {
            return new {{NODE}}(value);
        }
        if (value < current->key) {
            current->left = insertNode(current->left, value);
        } else if (value > current->key) {
            current->right = insertNode(current->right, value);
        } else {
            cout << "Duplicate key ignored: " << value << endl;
        }
        return current;
    }

    {{NODE}}* findMinNode({{NODE}}* current) {
        while (current != NULL && current->left != NULL) {
            current = current->left;
        }
        return current;
    }

    {{NODE}}* deleteNode({{NODE}}* current, {{TYPE}} value) {
        if (current == NULL) {
            return NULL;
        }
        if (value < current->key) {
            current->left = deleteNode(current->left, value);
        } else if (value > current->key) {
            current->right = deleteNode(current->right, value);
        } else {
            if (current->left == NULL) {
                {{NODE}}* right = current->right;
                delete current;
                return right;
            }
            if (current->right == NULL) {
                {{NODE}}* left = current->left;
                delete current;
                return left;
            }
            {{NODE}}* successor = findMinNode(current->right);
            current->key = successor->key;
            current->right = deleteNode(current->right, successor->key);
        }
        return current;
    }

    void inorderWalk({{NODE}}* current) {
        if (current == NULL) {
            return;
        }
        inorderWalk(current->left);
        cout << current->key << " ";
        inorderWalk(current->right);
    }

    void preorderWalk({{NODE}}* current) {
        if (current == NULL) {
            return;
        }
        cout << current->key << " ";
        preorderWalk(current->left);
        preorderWalk(current->right);
    }

    void postorderWalk({{NODE}}* current) {
        if (current == NULL) {
            return;
        }
        postorderWalk(current->left);
        postorderWalk(current->right);
        cout << current->key << " ";
    }

    int heightOf({{NODE}}* current) {
        if (current == NULL) {
            return 0;
        }
        int leftHeight = heightOf(current->left);
        int rightHeight = heightOf(current->right);
        return (leftHeight > rightHeight ? leftHeight : rightHeight) + 1;
    }

    int countOf({{NODE}}* current) {
        if (current == NULL) {
            return 0;
        }
        return 1 + countOf(current->left) + countOf(current->right);
    }

    int leavesOf({{NODE}}* current) {
        if (current == NULL) {
            return 0;
        }
        if (current->left == NULL && current->right == NULL) {
            return 1;
        }
        return leavesOf(current->left) + leavesOf(current->right);
    }

    void levelWalk({{NODE}}* current, int level) {
        if (current == NULL) {
            return;
        }
        if (level == 1) {
            cout << current->key << " ";
            return;
        }
        levelWalk(current->left, level - 1);
        levelWalk(current->right, level - 1);
    }

    void destroy({{NODE}}* current) {
        if (current == NULL) {
            return;
        }
        destroy(current->left);
        destroy(current->right);
        delete current;
    }

public:
    {{CLASS}}() {
        // An empty tree is just a NULL root; every operation starts from it.
        root = NULL;
    }

    ~{{CLASS}}() {
        destroy(root);
    }

    void insert({{TYPE}} value) {
        root = insertNode(root, value);
    }

    bool search({{TYPE}} value) {
        {{NODE}}* walk = root;
        while (walk != NULL) {
            if (value == walk->key) {
                return true;
            }
            walk = (value < walk->key) ? walk->left : walk->right;
        }
        return false;
    }

    void remove({{TYPE}} value) {
        if (!search(value)) {
            cout << "Value not found, nothing deleted: " << value << endl;
            return;
        }
        root = deleteNode(root, value);
    }

    {{TYPE}} minimum() {
        if (root == NULL) {
            cout << "Tree is empty, no minimum" << endl;
            return {{EMPTY_VALUE}};
        }
        return findMinNode(root)->key;
    }

    {{TYPE}} maximum() {
        if (root == NULL) {
            cout << "Tree is empty, no maximum" << endl;
            return {{EMPTY_VALUE}};
        }
        {{NODE}}* walk = root;
        while (walk->right != NULL) {
            walk = walk->right;
        }
        return walk->key;
    }

    int height() {
        return heightOf(root);
    }

    int count() {
        return countOf(root);
    }

    int leaves() {
        return leavesOf(root);
    }

    void inorder() {
        cout << "Inorder   : ";
        inorderWalk(root);
        cout << endl;
    }

    void preorder() {
        cout << "Preorder  : ";
        preorderWalk(root);
        cout << endl;
    }

    void postorder() {
        cout << "Postorder : ";
        postorderWalk(root);
        cout << endl;
    }

    void levelOrder() {
        // Level order needs the height only; no queue object is created.
        cout << "Level order: ";
        for (int level = 1; level <= height(); level++) {
            levelWalk(root, level);
        }
        cout << endl;
    }
};

int main() {
    {{CLASS}} tree;

    tree.insert({{D1}});
    tree.insert({{D2}});
    tree.insert({{D3}});
    tree.insert({{D4}});
    tree.insert(60);
    tree.insert(20);
    tree.insert(80);
    tree.insert(10);
    tree.insert(40);
    tree.insert(70);

    tree.inorder();
    tree.preorder();
    tree.postorder();
    tree.levelOrder();

    cout << "Height: " << tree.height() << endl;
    cout << "Nodes : " << tree.count() << endl;
    cout << "Leaves: " << tree.leaves() << endl;
    cout << "Minimum: " << tree.minimum() << "  Maximum: " << tree.maximum() << endl;

    cout << "Search " << {{D2}} << ": " << (tree.search({{D2}}) ? "found" : "not found") << endl;
    cout << "Search 999: " << (tree.search(999) ? "found" : "not found") << endl;

    tree.remove({{D4}});
    tree.remove(999);
    tree.inorder();

    system("pause");
    return 0;
}
'''


@template("avl")
def _avl():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

class {{NODE}} {
public:
    {{TYPE}} key;
    {{NODE}}* left;
    {{NODE}}* right;
    int height;

    {{NODE}}({{TYPE}} value) {
        key = value;
        left = NULL;
        right = NULL;
        height = 1;
    }
};

class {{CLASS}} {
private:
    {{NODE}}* root;

    int heightOf({{NODE}}* node) {
        return (node == NULL) ? 0 : node->height;
    }

    int balanceOf({{NODE}}* node) {
        // Positive means left heavy, negative means right heavy.
        if (node == NULL) {
            return 0;
        }
        return heightOf(node->left) - heightOf(node->right);
    }

    void updateHeight({{NODE}}* node) {
        int leftHeight = heightOf(node->left);
        int rightHeight = heightOf(node->right);
        node->height = (leftHeight > rightHeight ? leftHeight : rightHeight) + 1;
    }

    {{NODE}}* rotateRight({{NODE}}* y) {
        // LL case: y's left child x becomes the new root of this subtree.
        {{NODE}}* x = y->left;
        {{NODE}}* middle = x->right;
        x->right = y;
        y->left = middle;
        updateHeight(y);
        updateHeight(x);
        return x;
    }

    {{NODE}}* rotateLeft({{NODE}}* x) {
        // RR case: mirror image of rotateRight.
        {{NODE}}* y = x->right;
        {{NODE}}* middle = y->left;
        y->left = x;
        x->right = middle;
        updateHeight(x);
        updateHeight(y);
        return y;
    }

    {{NODE}}* insertNode({{NODE}}* node, {{TYPE}} value) {
        if (node == NULL) {
            return new {{NODE}}(value);
        }
        if (value < node->key) {
            node->left = insertNode(node->left, value);
        } else if (value > node->key) {
            node->right = insertNode(node->right, value);
        } else {
            cout << "Duplicate key ignored: " << value << endl;
            return node;
        }
        updateHeight(node);
        int balance = balanceOf(node);
        if (balance > 1 && value < node->left->key) {
            cout << "LL rotation at " << node->key << endl;
            return rotateRight(node);
        }
        if (balance < -1 && value > node->right->key) {
            cout << "RR rotation at " << node->key << endl;
            return rotateLeft(node);
        }
        if (balance > 1 && value > node->left->key) {
            cout << "LR rotation at " << node->key << endl;
            node->left = rotateLeft(node->left);
            return rotateRight(node);
        }
        if (balance < -1 && value < node->right->key) {
            cout << "RL rotation at " << node->key << endl;
            node->right = rotateRight(node->right);
            return rotateLeft(node);
        }
        return node;
    }

    {{NODE}}* minNode({{NODE}}* node) {
        while (node != NULL && node->left != NULL) {
            node = node->left;
        }
        return node;
    }

    {{NODE}}* deleteNode({{NODE}}* node, {{TYPE}} value) {
        if (node == NULL) {
            return NULL;
        }
        if (value < node->key) {
            node->left = deleteNode(node->left, value);
        } else if (value > node->key) {
            node->right = deleteNode(node->right, value);
        } else {
            if (node->left == NULL || node->right == NULL) {
                {{NODE}}* child = (node->left != NULL) ? node->left : node->right;
                if (child == NULL) {
                    delete node;
                    return NULL;
                }
                *node = *child;
                delete child;
            } else {
                {{NODE}}* successor = minNode(node->right);
                node->key = successor->key;
                node->right = deleteNode(node->right, successor->key);
            }
        }
        updateHeight(node);
        int balance = balanceOf(node);
        if (balance > 1 && balanceOf(node->left) >= 0) {
            return rotateRight(node);
        }
        if (balance > 1 && balanceOf(node->left) < 0) {
            node->left = rotateLeft(node->left);
            return rotateRight(node);
        }
        if (balance < -1 && balanceOf(node->right) <= 0) {
            return rotateLeft(node);
        }
        if (balance < -1 && balanceOf(node->right) > 0) {
            node->right = rotateRight(node->right);
            return rotateLeft(node);
        }
        return node;
    }

    void inorderWalk({{NODE}}* node) {
        if (node == NULL) {
            return;
        }
        inorderWalk(node->left);
        cout << node->key << "(h" << node->height << ") ";
        inorderWalk(node->right);
    }

    void showTree({{NODE}}* node, int depth) {
        // Rotated print: right subtree on top, so the tree reads sideways.
        if (node == NULL) {
            return;
        }
        showTree(node->right, depth + 1);
        for (int i = 0; i < depth; i++) {
            cout << "    ";
        }
        cout << node->key << endl;
        showTree(node->left, depth + 1);
    }

    void destroy({{NODE}}* node) {
        if (node == NULL) {
            return;
        }
        destroy(node->left);
        destroy(node->right);
        delete node;
    }

public:
    {{CLASS}}() {
        // The tree stays balanced: the height difference never passes one.
        root = NULL;
    }

    ~{{CLASS}}() {
        destroy(root);
    }

    void insert({{TYPE}} value) {
        root = insertNode(root, value);
    }

    void remove({{TYPE}} value) {
        if (!search(value)) {
            cout << "Value not found, nothing deleted: " << value << endl;
            return;
        }
        root = deleteNode(root, value);
    }

    bool search({{TYPE}} value) {
        {{NODE}}* walk = root;
        while (walk != NULL) {
            if (value == walk->key) {
                return true;
            }
            walk = (value < walk->key) ? walk->left : walk->right;
        }
        return false;
    }

    int height() {
        return heightOf(root);
    }

    int balance() {
        return balanceOf(root);
    }

    {{TYPE}} minimum() {
        if (root == NULL) {
            cout << "Tree is empty, no minimum" << endl;
            return {{EMPTY_VALUE}};
        }
        {{NODE}}* walk = root;
        while (walk->left != NULL) {
            walk = walk->left;
        }
        return walk->key;
    }

    void inorder() {
        cout << "Inorder: ";
        inorderWalk(root);
        cout << endl;
    }

    void print() {
        cout << "Tree (sideways):" << endl;
        showTree(root, 0);
    }
};

int main() {
    // Each block builds the smallest tree that forces one rotation case.
    {{CLASS}} leftLeft;
    leftLeft.insert(30);
    leftLeft.insert(20);
    leftLeft.insert(10);
    cout << "LL case: "; leftLeft.inorder();

    {{CLASS}} rightRight;
    rightRight.insert(10);
    rightRight.insert(20);
    rightRight.insert(30);
    cout << "RR case: "; rightRight.inorder();

    {{CLASS}} leftRight;
    leftRight.insert(30);
    leftRight.insert(10);
    leftRight.insert(20);
    cout << "LR case: "; leftRight.inorder();

    {{CLASS}} rightLeft;
    rightLeft.insert(10);
    rightLeft.insert(30);
    rightLeft.insert(20);
    cout << "RL case: "; rightLeft.inorder();

    // A larger tree with deletion: the tree rebalances after every change.
    {{CLASS}} tree;
    tree.insert({{D1}});
    tree.insert({{D2}});
    tree.insert({{D3}});
    tree.insert(40);
    tree.insert(50);
    tree.insert(25);
    tree.inorder();
    tree.print();

    tree.remove({{D4}});
    tree.inorder();
    cout << "Height: " << tree.height() << "  Balance: " << tree.balance() << endl;
    cout << "Smallest key: " << tree.minimum() << endl;
    cout << "Search " << {{D4}} << ": " << (tree.search({{D4}}) ? "found" : "not found") << endl;
    tree.remove(12345);

    system("pause");
    return 0;
}
'''


@template("heap_max")
def _heap_max():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int CAPACITY = {{CAP}};

class {{CLASS}} {
private:
    {{TYPE}} heap[CAPACITY];
    int count;

    void swapValues(int first, int second) {
        {{TYPE}} hold = heap[first];
        heap[first] = heap[second];
        heap[second] = hold;
    }

    void siftUp(int index) {
        // Parent of index is (index - 1) / 2; swap while the child is bigger.
        while (index > 0) {
            int parent = (index - 1) / 2;
            if (heap[index] <= heap[parent]) {
                return;
            }
            swapValues(index, parent);
            index = parent;
        }
    }

    void siftDown(int index) {
        while (true) {
            int largest = index;
            int left = 2 * index + 1;
            int right = 2 * index + 2;
            if (left < count && heap[left] > heap[largest]) {
                largest = left;
            }
            if (right < count && heap[right] > heap[largest]) {
                largest = right;
            }
            if (largest == index) {
                return;
            }
            swapValues(index, largest);
            index = largest;
        }
    }

public:
    {{CLASS}}() {
        // A max heap keeps the largest value at index 0, ready in O(1).
        count = 0;
    }

    bool isEmpty() {
        return count == 0;
    }

    bool isFull() {
        return count == CAPACITY;
    }

    void insert({{TYPE}} value) {
        if (isFull()) {
            cout << "Heap Overflow: cannot insert " << value << ", the heap is full" << endl;
            return;
        }
        heap[count] = value;
        count++;
        siftUp(count - 1);
    }

    {{TYPE}} peek() {
        if (isEmpty()) {
            cout << "Heap is empty, nothing at the top" << endl;
            return {{EMPTY_VALUE}};
        }
        return heap[0];
    }

    {{TYPE}} extractTop() {
        if (isEmpty()) {
            cout << "Heap Underflow: nothing to remove" << endl;
            return {{EMPTY_VALUE}};
        }
        {{TYPE}} top = heap[0];
        count--;
        heap[0] = heap[count];
        if (count > 0) {
            siftDown(0);
        }
        return top;
    }

    void buildHeap({{TYPE}} values[], int size) {
        // Bottom up build: only the internal nodes need sifting.
        if (size > CAPACITY) {
            cout << "Heap Overflow: " << size << " values do not fit" << endl;
            return;
        }
        for (int i = 0; i < size; i++) {
            heap[i] = values[i];
        }
        count = size;
        for (int i = count / 2 - 1; i >= 0; i--) {
            siftDown(i);
        }
    }

    void heapifyAt(int index) {
        if (index < 0 || index >= count) {
            cout << "Index out of range for heapify" << endl;
            return;
        }
        siftDown(index);
    }

    void heapSort() {
        // Repeatedly move the top to the end; the array ends up ascending.
        int saved = count;
        while (count > 1) {
            swapValues(0, count - 1);
            count--;
            siftDown(0);
        }
        count = saved;
        cout << "Heap sort ascending: ";
        for (int i = 0; i < count; i++) {
            cout << heap[i] << " ";
        }
        cout << endl;
    }

    void display() {
        if (isEmpty()) {
            cout << "Heap is empty" << endl;
            return;
        }
        cout << "Heap array: ";
        for (int i = 0; i < count; i++) {
            cout << heap[i] << " ";
        }
        cout << endl;
    }
};

int main() {
    {{CLASS}} heap;

    heap.insert({{D1}});
    heap.insert({{D2}});
    heap.insert({{D3}});
    heap.insert({{D4}});
    heap.display();
    cout << "Top: " << heap.peek() << endl;
    cout << "Extracted: " << heap.extractTop() << endl;
    heap.display();

    {{TYPE}} values[6] = { {{S1}}, {{S2}}, {{S3}}, {{S4}}, {{S5}}, {{S6}} };
    heap.buildHeap(values, 6);
    heap.display();
    heap.heapifyAt(1);
    heap.heapSort();

    heap.heapifyAt(99);
    while (!heap.isEmpty()) {
        heap.extractTop();
    }
    heap.extractTop();

    system("pause");
    return 0;
}
'''


@template("heap_min")
def _heap_min():
    text = TEMPLATES["heap_max"]
    text = text.replace("A max heap keeps the largest value at index 0", "A min heap keeps the smallest value at index 0")
    text = text.replace("if (heap[index] <= heap[parent])", "if (heap[index] >= heap[parent])")
    text = text.replace("heap[largest]", "heap[smallest]")
    text = text.replace("heap[left] > heap[smallest]", "heap[left] < heap[smallest]")
    text = text.replace("heap[right] > heap[smallest]", "heap[right] < heap[smallest]")
    text = text.replace("int largest = index;", "int smallest = index;")
    text = text.replace("largest = left;", "smallest = left;")
    text = text.replace("largest = right;", "smallest = right;")
    text = text.replace("if (largest == index)", "if (smallest == index)")
    text = text.replace("swapValues(index, largest);", "swapValues(index, smallest);")
    text = text.replace("index = largest;", "index = smallest;")
    text = text.replace("Heap sort ascending", "Heap sort descending")
    return text


@template("heap_sort")
def _heap_sort():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
using namespace std;

const int SIZE = {{CAP}};

class {{CLASS}} {
private:
    {{TYPE}} data[SIZE];
    int count;

    void swapValues(int first, int second) {
        {{TYPE}} hold = data[first];
        data[first] = data[second];
        data[second] = hold;
    }

    void siftDown(int index, int last) {
        // A max heap keeps the biggest value at the parent, so the sort ends ascending.
        while (true) {
            int largest = index;
            int left = 2 * index + 1;
            int right = 2 * index + 2;
            if (left <= last && data[left] > data[largest]) {
                largest = left;
            }
            if (right <= last && data[right] > data[largest]) {
                largest = right;
            }
            if (largest == index) {
                return;
            }
            swapValues(index, largest);
            index = largest;
        }
    }

public:
    {{CLASS}}() {
        // Nothing stored yet; the array is filled by insert().
        count = 0;
    }

    bool isEmpty() {
        return count == 0;
    }

    bool isFull() {
        return count == SIZE;
    }

    void insert({{TYPE}} value) {
        if (isFull()) {
            cout << "Array is full: cannot insert " << value << endl;
            return;
        }
        data[count] = value;
        count++;
    }

    void sort() {
        if (isEmpty()) {
            cout << "Nothing to sort: the array is empty" << endl;
            return;
        }
        // Phase 1: turn the whole array into a max heap, bottom up.
        for (int i = count / 2 - 1; i >= 0; i--) {
            siftDown(i, count - 1);
        }
        // Phase 2: the root is the biggest, swap it to the end and shrink the heap.
        for (int last = count - 1; last > 0; last--) {
            swapValues(0, last);
            siftDown(0, last - 1);
        }
    }

    void display() {
        if (isEmpty()) {
            cout << "The array is empty" << endl;
            return;
        }
        for (int i = 0; i < count; i++) {
            cout << data[i] << " ";
        }
        cout << endl;
    }

    {{TYPE}} valueAt(int index) {
        if (index < 0 || index >= count) {
            cout << "Index out of range: " << index << endl;
            return data[0];
        }
        return data[index];
    }
};

int main() {
    {{CLASS}} list;

    list.insert({{D1}});
    list.insert({{D2}});
    list.insert({{D3}});
    list.insert({{D4}});
    list.insert({{S1}});
    list.insert({{S2}});

    cout << "Before sorting: ";
    list.display();

    list.sort();

    cout << "After heap sort: ";
    list.display();
    cout << "Smallest value: " << list.valueAt(0) << endl;
    cout << "Largest value: " << list.valueAt(5) << endl;

    list.valueAt(99);

    {{CLASS}} emptyList;
    emptyList.sort();

    system("pause");
    return 0;
}
'''


@template("hash_chaining")
def _hash_chaining():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int TABLE_SIZE = {{CAP}};

class {{NODE}} {
public:
    int key;
    {{NODE}}* next;

    {{NODE}}(int value) {
        key = value;
        next = NULL;
    }
};

class {{CLASS}} {
private:
    {{NODE}}* table[TABLE_SIZE];
    int count;

    int hashOf(int key) {
        // Division method: key modulo table size gives the bucket index.
        int index = key % TABLE_SIZE;
        if (index < 0) {
            index = index + TABLE_SIZE;
        }
        return index;
    }

public:
    {{CLASS}}() {
        // Every bucket starts empty; collisions become a short chain.
        for (int i = 0; i < TABLE_SIZE; i++) {
            table[i] = NULL;
        }
        count = 0;
    }

    ~{{CLASS}}() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            {{NODE}}* walk = table[i];
            while (walk != NULL) {
                {{NODE}}* old = walk;
                walk = walk->next;
                delete old;
            }
            table[i] = NULL;
        }
    }

    void insert(int key) {
        int index = hashOf(key);
        {{NODE}}* walk = table[index];
        while (walk != NULL) {
            if (walk->key == key) {
                cout << "Duplicate key not inserted: " << key << endl;
                return;
            }
            walk = walk->next;
        }
        {{NODE}}* fresh = new {{NODE}}(key);
        fresh->next = table[index];
        table[index] = fresh;
        count++;
    }

    bool search(int key) {
        int index = hashOf(key);
        {{NODE}}* walk = table[index];
        while (walk != NULL) {
            if (walk->key == key) {
                return true;
            }
            walk = walk->next;
        }
        return false;
    }

    void remove(int key) {
        int index = hashOf(key);
        {{NODE}}* walk = table[index];
        {{NODE}}* previous = NULL;
        while (walk != NULL && walk->key != key) {
            previous = walk;
            walk = walk->next;
        }
        if (walk == NULL) {
            cout << "Key not found in the table: " << key << endl;
            return;
        }
        if (previous == NULL) {
            table[index] = walk->next;
        } else {
            previous->next = walk->next;
        }
        delete walk;
        count--;
    }

    double loadFactor() {
        return (double)count / TABLE_SIZE;
    }

    void display() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            cout << "Bucket " << i << ": ";
            {{NODE}}* walk = table[i];
            if (walk == NULL) {
                cout << "empty";
            }
            while (walk != NULL) {
                cout << walk->key << " -> ";
                walk = walk->next;
            }
            cout << endl;
        }
        cout << "Items: " << count << "  Load factor: " << loadFactor() << endl;
    }
};

int main() {
    {{CLASS}} table;

    table.insert({{D1}});
    table.insert({{D2}});
    table.insert({{D3}});
    table.insert({{D4}});
    table.insert({{D1}} + TABLE_SIZE);
    table.display();

    cout << "Search " << {{D2}} << ": " << (table.search({{D2}}) ? "found" : "not found") << endl;
    cout << "Search 777: " << (table.search(777) ? "found" : "not found") << endl;

    table.remove({{D3}});
    table.remove(777);
    table.display();

    system("pause");
    return 0;
}
'''


@template("hash_linear")
def _hash_linear():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int TABLE_SIZE = {{CAP}};
const int EMPTY = -1;
const int DELETED = -2;

class {{CLASS}} {
private:
    int table[TABLE_SIZE];
    int count;
    int collisions;

    int hashOf(int key) {
        int index = key % TABLE_SIZE;
        if (index < 0) {
            index = index + TABLE_SIZE;
        }
        return index;
    }

public:
    {{CLASS}}() {
        // EMPTY marks a free slot, DELETED marks a slot freed by delete so the
        // search can keep probing past it.
        for (int i = 0; i < TABLE_SIZE; i++) {
            table[i] = EMPTY;
        }
        count = 0;
        collisions = 0;
    }

    bool isFull() {
        return count == TABLE_SIZE;
    }

    void insert(int key) {
        if (isFull()) {
            cout << "Hash table overflow: no free slot for " << key << endl;
            return;
        }
        int index = hashOf(key);
        int start = index;
        while (table[index] != EMPTY && table[index] != DELETED) {
            if (table[index] == key) {
                cout << "Duplicate key not inserted: " << key << endl;
                return;
            }
            collisions++;
            index = (index + 1) % TABLE_SIZE;
            if (index == start) {
                cout << "Hash table overflow while inserting " << key << endl;
                return;
            }
        }
        table[index] = key;
        count++;
    }

    bool search(int key) {
        int index = hashOf(key);
        int probes = 0;
        while (table[index] != EMPTY && probes < TABLE_SIZE) {
            if (table[index] == key) {
                return true;
            }
            index = (index + 1) % TABLE_SIZE;
            probes++;
        }
        return false;
    }

    void remove(int key) {
        int index = hashOf(key);
        int probes = 0;
        while (table[index] != EMPTY && probes < TABLE_SIZE) {
            if (table[index] == key) {
                table[index] = DELETED;
                count--;
                return;
            }
            index = (index + 1) % TABLE_SIZE;
            probes++;
        }
        cout << "Key not found in the table: " << key << endl;
    }

    double loadFactor() {
        return (double)count / TABLE_SIZE;
    }

    void display() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            cout << "Slot " << i << ": ";
            if (table[i] == EMPTY) {
                cout << "empty";
            } else if (table[i] == DELETED) {
                cout << "deleted";
            } else {
                cout << table[i];
            }
            cout << endl;
        }
        cout << "Items: " << count << "  Collisions: " << collisions
             << "  Load factor: " << loadFactor() << endl;
    }
};

int main() {
    {{CLASS}} table;

    table.insert({{D1}});
    table.insert({{D2}});
    table.insert({{D3}});
    table.insert({{D4}});
    // These two keys hash to the same slot, so probing is visible.
    table.insert({{D1}} + TABLE_SIZE);
    table.insert({{D2}} + TABLE_SIZE);
    table.display();

    cout << "Search " << {{D4}} << ": " << (table.search({{D4}}) ? "found" : "not found") << endl;
    table.remove({{D4}});
    cout << "Search after delete: " << (table.search({{D4}}) ? "found" : "not found") << endl;
    table.remove(777);
    table.display();

    system("pause");
    return 0;
}
'''


@template("hash_quadratic")
def _hash_quadratic():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int TABLE_SIZE = {{CAP}};
const int EMPTY = -1;
const int DELETED = -2;

class {{CLASS}} {
private:
    int table[TABLE_SIZE];
    int count;
    int collisions;

    int hashOf(int key) {
        int index = key % TABLE_SIZE;
        if (index < 0) {
            index = index + TABLE_SIZE;
        }
        return index;
    }

public:
    {{CLASS}}() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            table[i] = EMPTY;
        }
        count = 0;
        collisions = 0;
    }

    bool isFull() {
        return count == TABLE_SIZE;
    }

    void insert(int key) {
        if (isFull()) {
            cout << "Hash table overflow: no free slot for " << key << endl;
            return;
        }
        int home = hashOf(key);
        for (int step = 0; step < TABLE_SIZE; step++) {
            // Quadratic probing: home + 1, +4, +9 ... wraps around the table.
            int index = (home + step * step) % TABLE_SIZE;
            if (table[index] == key) {
                cout << "Duplicate key not inserted: " << key << endl;
                return;
            }
            if (table[index] == EMPTY || table[index] == DELETED) {
                table[index] = key;
                count++;
                if (step > 0) {
                    collisions++;
                }
                return;
            }
        }
        cout << "Hash table overflow while inserting " << key << endl;
    }

    bool search(int key) {
        int home = hashOf(key);
        for (int step = 0; step < TABLE_SIZE; step++) {
            int index = (home + step * step) % TABLE_SIZE;
            if (table[index] == key) {
                return true;
            }
            if (table[index] == EMPTY) {
                return false;
            }
        }
        return false;
    }

    void remove(int key) {
        int home = hashOf(key);
        for (int step = 0; step < TABLE_SIZE; step++) {
            int index = (home + step * step) % TABLE_SIZE;
            if (table[index] == key) {
                table[index] = DELETED;
                count--;
                return;
            }
            if (table[index] == EMPTY) {
                break;
            }
        }
        cout << "Key not found in the table: " << key << endl;
    }

    double loadFactor() {
        return (double)count / TABLE_SIZE;
    }

    void display() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            cout << "Slot " << i << ": ";
            if (table[i] == EMPTY) {
                cout << "empty";
            } else if (table[i] == DELETED) {
                cout << "deleted";
            } else {
                cout << table[i];
            }
            cout << endl;
        }
        cout << "Items: " << count << "  Collisions: " << collisions
             << "  Load factor: " << loadFactor() << endl;
    }
};

int main() {
    {{CLASS}} table;

    table.insert({{D1}});
    table.insert({{D2}});
    table.insert({{D3}});
    table.insert({{D4}});
    table.insert({{D1}} + TABLE_SIZE);
    table.insert({{D1}} + 2 * TABLE_SIZE);
    table.display();

    cout << "Search " << {{D3}} << ": " << (table.search({{D3}}) ? "found" : "not found") << endl;
    table.remove({{D3}});
    cout << "Search after delete: " << (table.search({{D3}}) ? "found" : "not found") << endl;
    table.remove(777);
    table.display();

    system("pause");
    return 0;
}
'''


@template("graph_matrix_bfs")
def _graph_matrix_bfs():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int VERTICES = {{N}};

class {{CLASS}} {
private:
    int matrix[VERTICES][VERTICES];
    string names[VERTICES];
    int edgeCount;

public:
    {{CLASS}}() {
        // Row i, column j holds 1 when there is an edge from i to j.
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                matrix[i][j] = 0;
            }
            names[i] = "";
        }
        edgeCount = 0;
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Invalid vertex index" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int from, int to) {
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        matrix[from][to] = 1;
        matrix[to][from] = 1;
        edgeCount++;
    }

    void display() {
        cout << "Adjacency matrix (" << VERTICES << " x " << VERTICES << "):" << endl;
        cout << "     ";
        for (int i = 0; i < VERTICES; i++) {
            cout << names[i] << " ";
        }
        cout << endl;
        for (int i = 0; i < VERTICES; i++) {
            cout << names[i] << "    ";
            for (int j = 0; j < VERTICES; j++) {
                cout << matrix[i][j] << " ";
            }
            cout << endl;
        }
        cout << "Edges: " << edgeCount << endl;
    }

    void bfs(int start) {
        // BFS uses a plain array as a queue: enqueue at rear, serve from front.
        if (start < 0 || start >= VERTICES) {
            cout << "Invalid start vertex" << endl;
            return;
        }
        bool visited[VERTICES];
        for (int i = 0; i < VERTICES; i++) {
            visited[i] = false;
        }
        int queue[VERTICES];
        int front = 0;
        int rear = 0;
        int level[VERTICES];

        visited[start] = true;
        level[start] = 0;
        queue[rear] = start;
        rear++;

        cout << "BFS from " << names[start] << ": ";
        while (front < rear) {
            int current = queue[front];
            front++;
            cout << names[current] << "(level " << level[current] << ") ";
            for (int next = 0; next < VERTICES; next++) {
                if (matrix[current][next] == 1 && !visited[next]) {
                    visited[next] = true;
                    level[next] = level[current] + 1;
                    queue[rear] = next;
                    rear++;
                }
            }
        }
        cout << endl;

        for (int i = 0; i < VERTICES; i++) {
            if (!visited[i]) {
                cout << "Not reachable from " << names[start] << ": " << names[i] << endl;
            }
        }
    }

    void neighbors(int vertex) {
        if (vertex < 0 || vertex >= VERTICES) {
            cout << "Invalid vertex" << endl;
            return;
        }
        cout << "Neighbours of " << names[vertex] << ": ";
        for (int i = 0; i < VERTICES; i++) {
            if (matrix[vertex][i] == 1) {
                cout << names[i] << " ";
            }
        }
        cout << endl;
    }
};

int main() {
    {{CLASS}} graph;
    {{SETUP}}

    graph.display();
    graph.bfs({{START}});
    graph.neighbors({{START}});

    graph.addEdge(0, 99);
    graph.bfs(99);

    system("pause");
    return 0;
}
'''


@template("graph_list_bfs")
def _graph_list_bfs():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int VERTICES = {{N}};

class EdgeNode {
public:
    int to;
    EdgeNode* next;

    EdgeNode(int vertex) {
        to = vertex;
        next = NULL;
    }
};

class {{CLASS}} {
private:
    string names[VERTICES];
    EdgeNode* heads[VERTICES];
    int edgeCount;

public:
    {{CLASS}}() {
        // heads[i] is the start of the neighbour list of vertex i.
        for (int i = 0; i < VERTICES; i++) {
            heads[i] = NULL;
            names[i] = "";
        }
        edgeCount = 0;
    }

    ~{{CLASS}}() {
        for (int i = 0; i < VERTICES; i++) {
            EdgeNode* walk = heads[i];
            while (walk != NULL) {
                EdgeNode* old = walk;
                walk = walk->next;
                delete old;
            }
        }
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Invalid vertex index" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int from, int to) {
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        EdgeNode* fresh = new EdgeNode(to);
        fresh->next = heads[from];
        heads[from] = fresh;
        EdgeNode* mirror = new EdgeNode(from);
        mirror->next = heads[to];
        heads[to] = mirror;
        edgeCount++;
    }

    void display() {
        cout << "Adjacency list:" << endl;
        for (int i = 0; i < VERTICES; i++) {
            cout << names[i] << " -> ";
            EdgeNode* walk = heads[i];
            while (walk != NULL) {
                cout << names[walk->to] << " ";
                walk = walk->next;
            }
            cout << endl;
        }
        cout << "Edges: " << edgeCount << endl;
    }

    void bfs(int start) {
        if (start < 0 || start >= VERTICES) {
            cout << "Invalid start vertex" << endl;
            return;
        }
        bool visited[VERTICES];
        for (int i = 0; i < VERTICES; i++) {
            visited[i] = false;
        }
        int queue[VERTICES];
        int front = 0;
        int rear = 0;
        int level[VERTICES];

        visited[start] = true;
        level[start] = 0;
        queue[rear] = start;
        rear++;

        cout << "BFS from " << names[start] << ": ";
        while (front < rear) {
            int current = queue[front];
            front++;
            cout << names[current] << "(level " << level[current] << ") ";
            EdgeNode* walk = heads[current];
            while (walk != NULL) {
                if (!visited[walk->to]) {
                    visited[walk->to] = true;
                    level[walk->to] = level[current] + 1;
                    queue[rear] = walk->to;
                    rear++;
                }
                walk = walk->next;
            }
        }
        cout << endl;

        for (int i = 0; i < VERTICES; i++) {
            if (!visited[i]) {
                cout << "Not reachable from " << names[start] << ": " << names[i] << endl;
            }
        }
    }
};

int main() {
    {{CLASS}} graph;
    {{SETUP}}

    graph.display();
    graph.bfs({{START}});

    graph.addEdge(0, 99);

    system("pause");
    return 0;
}
'''


@template("graph_dfs")
def _graph_dfs():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int VERTICES = {{N}};

class {{CLASS}} {
private:
    int matrix[VERTICES][VERTICES];
    string names[VERTICES];
    bool visited[VERTICES];
    int order[VERTICES];
    int seen;

    void dfsVisit(int vertex) {
        // Depth first: mark, record, then dive into the first unvisited neighbour.
        visited[vertex] = true;
        order[seen] = vertex;
        seen++;
        cout << names[vertex] << " ";
        for (int next = 0; next < VERTICES; next++) {
            if (matrix[vertex][next] == 1 && !visited[next]) {
                dfsVisit(next);
            }
        }
    }

public:
    {{CLASS}}() {
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                matrix[i][j] = 0;
            }
            names[i] = "";
            visited[i] = false;
        }
        seen = 0;
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Invalid vertex index" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int from, int to) {
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        matrix[from][to] = 1;
        matrix[to][from] = 1;
    }

    void dfs(int start) {
        if (start < 0 || start >= VERTICES) {
            cout << "Invalid start vertex" << endl;
            return;
        }
        for (int i = 0; i < VERTICES; i++) {
            visited[i] = false;
        }
        seen = 0;
        cout << "DFS from " << names[start] << ": ";
        dfsVisit(start);
        cout << endl;
        cout << "Discovery order: ";
        for (int i = 0; i < seen; i++) {
            cout << names[order[i]] << " ";
        }
        cout << endl;
        for (int i = 0; i < VERTICES; i++) {
            if (!visited[i]) {
                cout << "Not reachable from " << names[start] << ": " << names[i] << endl;
            }
        }
    }

    void display() {
        cout << "Adjacency matrix:" << endl;
        for (int i = 0; i < VERTICES; i++) {
            cout << names[i] << " ";
            for (int j = 0; j < VERTICES; j++) {
                cout << matrix[i][j] << " ";
            }
            cout << endl;
        }
    }
};

int main() {
    {{CLASS}} graph;
    {{SETUP}}

    graph.display();
    graph.dfs({{START}});
    graph.dfs({{START2}});
    graph.dfs(99);

    system("pause");
    return 0;
}
'''


@template("graph_dfs_iterative")
def _graph_dfs_iterative():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int VERTICES = {{N}};

class {{CLASS}} {
private:
    int matrix[VERTICES][VERTICES];
    string names[VERTICES];

public:
    {{CLASS}}() {
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                matrix[i][j] = 0;
            }
            names[i] = "";
        }
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Invalid vertex index" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int from, int to) {
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        matrix[from][to] = 1;
        matrix[to][from] = 1;
    }

    void dfsIterative(int start) {
        // The recursion is replaced by an explicit stack of vertex numbers.
        if (start < 0 || start >= VERTICES) {
            cout << "Invalid start vertex" << endl;
            return;
        }
        bool visited[VERTICES];
        for (int i = 0; i < VERTICES; i++) {
            visited[i] = false;
        }
        int stack[VERTICES];
        int topIndex = -1;
        topIndex++;
        stack[topIndex] = start;

        cout << "Iterative DFS from " << names[start] << ": ";
        while (topIndex >= 0) {
            int current = stack[topIndex];
            topIndex--;
            if (visited[current]) {
                continue;
            }
            visited[current] = true;
            cout << names[current] << " ";
            for (int next = VERTICES - 1; next >= 0; next--) {
                if (matrix[current][next] == 1 && !visited[next]) {
                    topIndex++;
                    stack[topIndex] = next;
                }
            }
        }
        cout << endl;

        for (int i = 0; i < VERTICES; i++) {
            if (!visited[i]) {
                cout << "Not reachable from " << names[start] << ": " << names[i] << endl;
            }
        }
    }

    void display() {
        cout << "Adjacency matrix:" << endl;
        for (int i = 0; i < VERTICES; i++) {
            cout << names[i] << " ";
            for (int j = 0; j < VERTICES; j++) {
                cout << matrix[i][j] << " ";
            }
            cout << endl;
        }
    }
};

int main() {
    {{CLASS}} graph;
    {{SETUP}}

    graph.display();
    graph.dfsIterative({{START}});
    graph.dfsIterative(99);

    system("pause");
    return 0;
}
'''


@template("graph_dijkstra")
def _graph_dijkstra():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int VERTICES = {{N}};
const int INF = 1000000;

class {{CLASS}} {
private:
    int cost[VERTICES][VERTICES];
    string names[VERTICES];

public:
    {{CLASS}}() {
        // cost[i][j] is the weight of the edge i-j, INF when there is no road.
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                cost[i][j] = (i == j) ? 0 : INF;
            }
            names[i] = "";
        }
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Invalid vertex index" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int from, int to, int weight) {
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        if (weight < 0) {
            cout << "Negative weight not allowed for Dijkstra" << endl;
            return;
        }
        cost[from][to] = weight;
        cost[to][from] = weight;
    }

    void dijkstra(int source) {
        if (source < 0 || source >= VERTICES) {
            cout << "Invalid source vertex" << endl;
            return;
        }
        int distance[VERTICES];
        int previous[VERTICES];
        bool done[VERTICES];

        for (int i = 0; i < VERTICES; i++) {
            distance[i] = INF;
            previous[i] = -1;
            done[i] = false;
        }
        distance[source] = 0;

        for (int round = 0; round < VERTICES; round++) {
            // Pick the closest vertex that is not finished yet.
            int best = -1;
            for (int i = 0; i < VERTICES; i++) {
                if (!done[i] && distance[i] < INF) {
                    if (best == -1 || distance[i] < distance[best]) {
                        best = i;
                    }
                }
            }
            if (best == -1) {
                break;
            }
            done[best] = true;
            for (int next = 0; next < VERTICES; next++) {
                if (cost[best][next] < INF && cost[best][next] > 0) {
                    int candidate = distance[best] + cost[best][next];
                    if (candidate < distance[next]) {
                        distance[next] = candidate;
                        previous[next] = best;
                    }
                }
            }
        }

        report(source, distance, previous);
    }

    void report(int source, int distance[], int previous[]) {
        cout << "Shortest distances from " << names[source] << ":" << endl;
        for (int i = 0; i < VERTICES; i++) {
            cout << "  " << names[i] << " : ";
            if (distance[i] == INF) {
                cout << "not reachable" << endl;
            } else {
                cout << distance[i] << "   path: ";
                printPath(previous, i);
                cout << endl;
            }
        }
    }

    void printPath(int previous[], int target) {
        if (previous[target] == -1) {
            cout << names[target];
            return;
        }
        int chain[VERTICES];
        int length = 0;
        int walk = target;
        while (walk != -1 && length < VERTICES) {
            chain[length] = walk;
            length++;
            walk = previous[walk];
        }
        for (int i = length - 1; i >= 0; i--) {
            cout << names[chain[i]];
            if (i > 0) {
                cout << " -> ";
            }
        }
    }

    void display() {
        cout << "Weighted matrix (INF = no road):" << endl;
        for (int i = 0; i < VERTICES; i++) {
            cout << names[i] << " ";
            for (int j = 0; j < VERTICES; j++) {
                if (cost[i][j] == INF) {
                    cout << "INF ";
                } else {
                    cout << cost[i][j] << " ";
                }
            }
            cout << endl;
        }
    }
};

int main() {
    {{CLASS}} graph;
    {{SETUP}}

    graph.display();
    graph.dijkstra({{START}});
    graph.dijkstra(99);
    graph.addEdge(0, 1, -5);

    system("pause");
    return 0;
}
'''


@template("graph_prim")
def _graph_prim():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int VERTICES = {{N}};
const int INF = 1000000;

class {{CLASS}} {
private:
    int cost[VERTICES][VERTICES];
    string names[VERTICES];

public:
    {{CLASS}}() {
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                cost[i][j] = (i == j) ? 0 : INF;
            }
            names[i] = "";
        }
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Invalid vertex index" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int from, int to, int weight) {
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        if (weight < 0) {
            cout << "Negative weight not allowed" << endl;
            return;
        }
        cost[from][to] = weight;
        cost[to][from] = weight;
    }

    int cheapest(int key[], bool inTree[]) {
        int best = -1;
        for (int i = 0; i < VERTICES; i++) {
            if (!inTree[i] && key[i] < INF) {
                if (best == -1 || key[i] < key[best]) {
                    best = i;
                }
            }
        }
        return best;
    }

    void prim(int start) {
        if (start < 0 || start >= VERTICES) {
            cout << "Invalid start vertex" << endl;
            return;
        }
        int key[VERTICES];
        int parent[VERTICES];
        bool inTree[VERTICES];

        for (int i = 0; i < VERTICES; i++) {
            key[i] = INF;
            parent[i] = -1;
            inTree[i] = false;
        }
        key[start] = 0;

        int total = 0;
        cout << "Minimum spanning tree from " << names[start] << ":" << endl;
        for (int round = 0; round < VERTICES; round++) {
            int best = cheapest(key, inTree);
            if (best == -1) {
                cout << "Graph is disconnected: some vertices are unreachable" << endl;
                break;
            }
            inTree[best] = true;
            if (parent[best] != -1) {
                cout << "  " << names[parent[best]] << " - " << names[best]
                     << " : " << key[best] << endl;
                total = total + key[best];
            }
            for (int next = 0; next < VERTICES; next++) {
                if (cost[best][next] < INF && cost[best][next] > 0 && !inTree[next]) {
                    if (cost[best][next] < key[next]) {
                        key[next] = cost[best][next];
                        parent[next] = best;
                    }
                }
            }
        }
        cout << "Total cost of the tree: " << total << endl;
    }
};

int main() {
    {{CLASS}} graph;
    {{SETUP}}

    graph.prim({{START}});
    graph.prim(99);

    system("pause");
    return 0;
}
'''


@template("graph_kruskal")
def _graph_kruskal():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int VERTICES = {{N}};
const int MAX_EDGES = {{M}};

class {{CLASS}} {
private:
    string names[VERTICES];
    int from[MAX_EDGES];
    int to[MAX_EDGES];
    int weight[MAX_EDGES];
    int edgeCount;

    int findRoot(int parent[], int vertex) {
        // Follow the parent chain until a vertex is its own parent.
        while (parent[vertex] != vertex) {
            vertex = parent[vertex];
        }
        return vertex;
    }

public:
    {{CLASS}}() {
        // Kruskal keeps a flat list of edges sorted by weight.
        for (int i = 0; i < VERTICES; i++) {
            names[i] = "";
        }
        edgeCount = 0;
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Invalid vertex index" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int one, int two, int cost) {
        if (one < 0 || two < 0 || one >= VERTICES || two >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        if (edgeCount >= MAX_EDGES) {
            cout << "Edge list overflow: no room for more edges" << endl;
            return;
        }
        from[edgeCount] = one;
        to[edgeCount] = two;
        weight[edgeCount] = cost;
        edgeCount++;
    }

    void sortEdges() {
        // Simple selection sort on the small edge list.
        for (int i = 0; i < edgeCount - 1; i++) {
            int smallest = i;
            for (int j = i + 1; j < edgeCount; j++) {
                if (weight[j] < weight[smallest]) {
                    smallest = j;
                }
            }
            if (smallest != i) {
                int hold = weight[i];
                weight[i] = weight[smallest];
                weight[smallest] = hold;
                hold = from[i];
                from[i] = from[smallest];
                from[smallest] = hold;
                hold = to[i];
                to[i] = to[smallest];
                to[smallest] = hold;
            }
        }
    }

    void kruskal() {
        if (edgeCount == 0) {
            cout << "No edges in the graph" << endl;
            return;
        }
        sortEdges();
        int parent[VERTICES];
        for (int i = 0; i < VERTICES; i++) {
            parent[i] = i;
        }
        int total = 0;
        int chosen = 0;
        cout << "Kruskal minimum spanning tree:" << endl;
        for (int i = 0; i < edgeCount; i++) {
            int rootOne = findRoot(parent, from[i]);
            int rootTwo = findRoot(parent, to[i]);
            if (rootOne == rootTwo) {
                cout << "  skipped " << names[from[i]] << " - " << names[to[i]]
                     << " : it would close a cycle" << endl;
                continue;
            }
            parent[rootOne] = rootTwo;
            cout << "  " << names[from[i]] << " - " << names[to[i]]
                 << " : " << weight[i] << endl;
            total = total + weight[i];
            chosen++;
        }
        cout << "Edges in the tree: " << chosen << "  Total cost: " << total << endl;
        if (chosen < VERTICES - 1) {
            cout << "Graph is disconnected: the tree does not cover every vertex" << endl;
        }
    }
};

int main() {
    {{CLASS}} graph;
    {{SETUP}}

    graph.kruskal();
    graph.addEdge(0, 99, 3);

    system("pause");
    return 0;
}
'''


@template("graph_cycle")
def _graph_cycle():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int VERTICES = {{N}};

class {{CLASS}} {
private:
    int matrix[VERTICES][VERTICES];
    string names[VERTICES];
    int state[VERTICES];
    bool found;
    int cycle[VERTICES + 1];
    int cycleLength;

    void visit(int vertex) {
        // WHITE = unvisited, GREY = on the current path, BLACK = finished.
        state[vertex] = 1;
        for (int next = 0; next < VERTICES && !found; next++) {
            if (matrix[vertex][next] != 1) {
                continue;
            }
            if (state[next] == 1) {
                found = true;
                cycle[0] = next;
                cycle[1] = vertex;
                cycleLength = 2;
                return;
            }
            if (state[next] == 0) {
                visit(next);
                if (found) {
                    if (cycleLength < VERTICES + 1) {
                        cycle[cycleLength] = vertex;
                        cycleLength++;
                    }
                    return;
                }
            }
        }
        state[vertex] = 2;
    }

public:
    {{CLASS}}() {
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                matrix[i][j] = 0;
            }
            names[i] = "";
            state[i] = 0;
        }
        found = false;
        cycleLength = 0;
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Invalid vertex index" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int from, int to) {
        // Directed edge: from -> to only.
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        matrix[from][to] = 1;
    }

    void detectCycle() {
        for (int i = 0; i < VERTICES; i++) {
            state[i] = 0;
        }
        found = false;
        cycleLength = 0;
        for (int i = 0; i < VERTICES && !found; i++) {
            if (state[i] == 0) {
                visit(i);
            }
        }
        if (!found) {
            cout << "No cycle in the graph (it is a DAG)" << endl;
            return;
        }
        cout << "Cycle found: ";
        for (int i = 0; i < cycleLength; i++) {
            cout << names[cycle[i]];
            if (i + 1 < cycleLength) {
                cout << " -> ";
            }
        }
        cout << endl;
    }

    void display() {
        cout << "Directed adjacency matrix:" << endl;
        for (int i = 0; i < VERTICES; i++) {
            cout << names[i] << " ";
            for (int j = 0; j < VERTICES; j++) {
                cout << matrix[i][j] << " ";
            }
            cout << endl;
        }
    }
};

int main() {
    {{CLASS}} graph;
    {{SETUP}}

    graph.display();
    graph.detectCycle();
    graph.addEdge(0, 99);

    system("pause");
    return 0;
}
'''


@template("graph_topological")
def _graph_topological():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int VERTICES = {{N}};

class {{CLASS}} {
private:
    int matrix[VERTICES][VERTICES];
    string names[VERTICES];

public:
    {{CLASS}}() {
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                matrix[i][j] = 0;
            }
            names[i] = "";
        }
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Invalid vertex index" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int from, int to) {
        // from must be finished before to starts.
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        matrix[from][to] = 1;
    }

    void buildIndegree(int indegree[]) {
        for (int i = 0; i < VERTICES; i++) {
            indegree[i] = 0;
        }
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                if (matrix[i][j] == 1) {
                    indegree[j]++;
                }
            }
        }
    }

    void topologicalSort() {
        // Kahn's method: start with every vertex that has no prerequisite.
        int indegree[VERTICES];
        buildIndegree(indegree);
        int queue[VERTICES];
        int front = 0;
        int rear = 0;
        for (int i = 0; i < VERTICES; i++) {
            if (indegree[i] == 0) {
                queue[rear] = i;
                rear++;
            }
        }
        int order[VERTICES];
        int served = 0;
        while (front < rear) {
            int current = queue[front];
            front++;
            order[served] = current;
            served++;
            for (int next = 0; next < VERTICES; next++) {
                if (matrix[current][next] == 1) {
                    indegree[next]--;
                    if (indegree[next] == 0) {
                        queue[rear] = next;
                        rear++;
                    }
                }
            }
        }
        if (served < VERTICES) {
            cout << "Cycle detected: no valid topological order exists" << endl;
            return;
        }
        printOrder(order, served);
    }

    void printOrder(int order[], int served) {
        cout << "Topological order: ";
        for (int i = 0; i < served; i++) {
            cout << names[order[i]];
            if (i + 1 < served) {
                cout << " -> ";
            }
        }
        cout << endl;
    }
};

int main() {
    {{CLASS}} graph;
    {{SETUP}}

    graph.topologicalSort();
    graph.addEdge(0, 99);

    system("pause");
    return 0;
}
'''


@template("graph_components")
def _graph_components():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int VERTICES = {{N}};

class {{CLASS}} {
private:
    int matrix[VERTICES][VERTICES];
    string names[VERTICES];
    bool visited[VERTICES];

    void explore(int vertex) {
        visited[vertex] = true;
        cout << names[vertex] << " ";
        for (int next = 0; next < VERTICES; next++) {
            if (matrix[vertex][next] == 1 && !visited[next]) {
                explore(next);
            }
        }
    }

public:
    {{CLASS}}() {
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                matrix[i][j] = 0;
            }
            names[i] = "";
            visited[i] = false;
        }
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Invalid vertex index" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int from, int to) {
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        matrix[from][to] = 1;
        matrix[to][from] = 1;
    }

    void countComponents() {
        for (int i = 0; i < VERTICES; i++) {
            visited[i] = false;
        }
        int components = 0;
        for (int i = 0; i < VERTICES; i++) {
            if (!visited[i]) {
                components++;
                cout << "Component " << components << ": ";
                explore(i);
                cout << endl;
            }
        }
        cout << "Total connected components: " << components << endl;
        if (components > 1) {
            cout << "The graph is not fully connected" << endl;
        }
    }
};

int main() {
    {{CLASS}} graph;
    {{SETUP}}

    graph.countComponents();
    graph.addEdge(0, 99);

    system("pause");
    return 0;
}
'''


@template("stack_balanced")
def _stack_balanced():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
#include <string>
using namespace std;

const int CAPACITY = {{CAP}};

class {{CLASS}} {
private:
    char items[CAPACITY];
    int topIndex;

public:
    {{CLASS}}() {
        // Only opening brackets are ever pushed, so the stack stays small.
        topIndex = -1;
    }

    bool isEmpty() {
        return topIndex == -1;
    }

    bool isFull() {
        return topIndex == CAPACITY - 1;
    }

    void push(char value) {
        if (isFull()) {
            cout << "Stack Overflow: the expression has too many open brackets" << endl;
            return;
        }
        topIndex++;
        items[topIndex] = value;
    }

    char pop() {
        if (isEmpty()) {
            cout << "Stack Underflow: no open bracket left" << endl;
            return '\0';
        }
        char value = items[topIndex];
        topIndex--;
        return value;
    }

    char peek() {
        if (isEmpty()) {
            return '\0';
        }
        return items[topIndex];
    }

    bool matches(char open, char close) {
        return (open == '(' && close == ')') || (open == '{' && close == '}')
            || (open == '[' && close == ']');
    }

    bool isBalanced(string expression) {
        while (!isEmpty()) {
            pop();
        }
        for (int i = 0; i < (int)expression.length(); i++) {
            char symbol = expression[i];
            if (symbol == '(' || symbol == '{' || symbol == '[') {
                push(symbol);
            } else if (symbol == ')' || symbol == '}' || symbol == ']') {
                if (isEmpty()) {
                    cout << "Unmatched closing bracket at position " << i << endl;
                    return false;
                }
                char open = pop();
                if (!matches(open, symbol)) {
                    cout << "Mismatched pair at position " << i << endl;
                    return false;
                }
            }
        }
        if (!isEmpty()) {
            cout << "Bracket left open at the end of the expression" << endl;
            return false;
        }
        return true;
    }
};

int main() {
    {{CLASS}} checker;

    string tests[4] = { {{D1}}, {{D2}}, {{D3}}, {{D4}} };
    for (int i = 0; i < 4; i++) {
        cout << tests[i] << " -> "
             << (checker.isBalanced(tests[i]) ? "balanced" : "not balanced") << endl;
    }

    system("pause");
    return 0;
}
'''


@template("stack_infix_postfix")
def _stack_infix_postfix():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
#include <string>
using namespace std;

const int CAPACITY = {{CAP}};

class {{CLASS}} {
private:
    char items[CAPACITY];
    int topIndex;

    int precedence(char symbol) {
        // Multiplicative operators bind tighter than additive ones.
        if (symbol == '*' || symbol == '/') {
            return 2;
        }
        if (symbol == '+' || symbol == '-') {
            return 1;
        }
        return 0;
    }

public:
    {{CLASS}}() {
        topIndex = -1;
    }

    bool isEmpty() {
        return topIndex == -1;
    }

    bool isFull() {
        return topIndex == CAPACITY - 1;
    }

    void push(char value) {
        if (isFull()) {
            cout << "Stack Overflow: expression too long for the stack" << endl;
            return;
        }
        topIndex++;
        items[topIndex] = value;
    }

    char pop() {
        if (isEmpty()) {
            cout << "Stack Underflow: no operator left" << endl;
            return '\0';
        }
        char value = items[topIndex];
        topIndex--;
        return value;
    }

    char peek() {
        if (isEmpty()) {
            return '\0';
        }
        return items[topIndex];
    }

    string toPostfix(string infix) {
        string postfix = "";
        while (!isEmpty()) {
            pop();
        }
        for (int i = 0; i < (int)infix.length(); i++) {
            char symbol = infix[i];
            if (symbol == ' ') {
                continue;
            }
            if ((symbol >= 'a' && symbol <= 'z') || (symbol >= '0' && symbol <= '9')) {
                postfix = postfix + symbol;
            } else if (symbol == '(') {
                push(symbol);
            } else if (symbol == ')') {
                while (!isEmpty() && peek() != '(') {
                    postfix = postfix + pop();
                }
                if (!isEmpty()) {
                    pop();
                }
            } else {
                // Pop every operator that binds at least as tightly.
                while (!isEmpty() && precedence(peek()) >= precedence(symbol)) {
                    postfix = postfix + pop();
                }
                push(symbol);
            }
        }
        while (!isEmpty()) {
            postfix = postfix + pop();
        }
        return postfix;
    }
};

int main() {
    {{CLASS}} converter;

    string tests[4] = { {{D1}}, {{D2}}, {{D3}}, {{D4}} };
    for (int i = 0; i < 4; i++) {
        cout << tests[i] << " -> " << converter.toPostfix(tests[i]) << endl;
    }

    system("pause");
    return 0;
}
'''


@template("stack_postfix_eval")
def _stack_postfix_eval():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
#include <string>
using namespace std;

const int CAPACITY = {{CAP}};

class {{CLASS}} {
private:
    int items[CAPACITY];
    int topIndex;

    int apply(int left, int right, char symbol) {
        if (symbol == '+') {
            return left + right;
        }
        if (symbol == '-') {
            return left - right;
        }
        if (symbol == '*') {
            return left * right;
        }
        if (symbol == '/') {
            if (right == 0) {
                cout << "Division by zero is not allowed" << endl;
                return 0;
            }
            return left / right;
        }
        return 0;
    }

public:
    {{CLASS}}() {
        topIndex = -1;
    }

    bool isEmpty() {
        return topIndex == -1;
    }

    bool isFull() {
        return topIndex == CAPACITY - 1;
    }

    void push(int value) {
        if (isFull()) {
            cout << "Stack Overflow: the expression has too many operands" << endl;
            return;
        }
        topIndex++;
        items[topIndex] = value;
    }

    int pop() {
        if (isEmpty()) {
            cout << "Stack Underflow: not enough operands" << endl;
            return 0;
        }
        int value = items[topIndex];
        topIndex--;
        return value;
    }

    int evaluate(string postfix) {
        while (!isEmpty()) {
            pop();
        }
        for (int i = 0; i < (int)postfix.length(); i++) {
            char symbol = postfix[i];
            if (symbol == ' ') {
                continue;
            }
            if (symbol >= '0' && symbol <= '9') {
                push(symbol - '0');
            } else {
                int right = pop();
                int left = pop();
                push(apply(left, right, symbol));
            }
        }
        int result = pop();
        if (!isEmpty()) {
            cout << "Warning: operands left over, the expression is not valid" << endl;
        }
        return result;
    }
};

int main() {
    {{CLASS}} calculator;

    string tests[4] = { {{D1}}, {{D2}}, {{D3}}, {{D4}} };
    for (int i = 0; i < 4; i++) {
        cout << tests[i] << " = " << calculator.evaluate(tests[i]) << endl;
    }

    system("pause");
    return 0;
}
'''


@template("queue_two_stacks")
def _queue_two_stacks():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int CAPACITY = {{CAP}};

class {{CLASS}} {
private:
    {{TYPE}} inbox[CAPACITY];
    {{TYPE}} outbox[CAPACITY];
    int inTop;
    int outTop;
    int count;

    void shift() {
        // Move everything across only when the outbox is empty: O(1) per item.
        while (inTop >= 0) {
            outTop++;
            outbox[outTop] = inbox[inTop];
            inTop--;
        }
    }

public:
    {{CLASS}}() {
        inTop = -1;
        outTop = -1;
        count = 0;
    }

    bool isEmpty() {
        return count == 0;
    }

    bool isFull() {
        return count == CAPACITY;
    }

    void enqueue({{TYPE}} value) {
        if (isFull()) {
            cout << "Queue Overflow: the queue is full" << endl;
            return;
        }
        inTop++;
        inbox[inTop] = value;
        count++;
    }

    {{TYPE}} dequeue() {
        if (isEmpty()) {
            cout << "Queue Underflow: the queue is empty" << endl;
            return {{EMPTY_VALUE}};
        }
        if (outTop == -1) {
            shift();
        }
        {{TYPE}} value = outbox[outTop];
        outTop--;
        count--;
        return value;
    }

    {{TYPE}} front() {
        if (isEmpty()) {
            cout << "Queue Underflow: nothing at the front" << endl;
            return {{EMPTY_VALUE}};
        }
        if (outTop == -1) {
            shift();
        }
        if (outTop >= 0) {
            return outbox[outTop];
        }
        return {{EMPTY_VALUE}};
    }

    void display() {
        if (isEmpty()) {
            cout << "Queue is empty" << endl;
            return;
        }
        cout << "Queue from front to rear: ";
        for (int i = outTop; i >= 0; i--) {
            cout << outbox[i] << " ";
        }
        for (int i = 0; i <= inTop; i++) {
            cout << inbox[i] << " ";
        }
        cout << endl;
    }
};

int main() {
    {{CLASS}} queue;

    queue.enqueue({{D1}});
    queue.enqueue({{D2}});
    queue.enqueue({{D3}});
    queue.display();
    cout << "Front: " << queue.front() << endl;
    cout << "Dequeued: " << queue.dequeue() << endl;
    queue.enqueue({{D4}});
    queue.display();

    while (!queue.isEmpty()) {
        queue.dequeue();
    }
    queue.dequeue();

    system("pause");
    return 0;
}
'''


# ---------------------------------------------------------------------------
# scenarios: every entry becomes one file
# ---------------------------------------------------------------------------

def scenario(slug, title, words, demo, cls, typ="int", cap=8, empty=None,
             s=None, graph=None):
    entry = {"slug": slug, "title": title, "keywords": words, "cls": cls,
             "type": typ, "cap": cap, "empty": empty,
             "demo": demo, "build": s or "", "graph": graph or {}}
    if typ == "string" and entry["empty"] is None:
        entry["empty"] = '""'
    if entry["empty"] is None:
        entry["empty"] = "0"
    return entry


# graph builders -------------------------------------------------------------

def named(entries):
    return "\n".join('    graph.setName(%d, "%s");' % (i, name) for i, name in entries)


def edges(pairs, weight=None):
    out = []
    for pair in pairs:
        if weight is None:
            out.append("    graph.addEdge(%d, %d);" % pair)
        else:
            out.append("    graph.addEdge(%d, %d, %d);" % (pair[0], pair[1], pair[2]))
    return "\n".join(out)


CITY_NAMES = [(0, "Lahore"), (1, "Sialkot"), (2, "Islamabad"), (3, "Faisalabad"),
              (4, "Multan"), (5, "Karachi"), (6, "Quetta"), (7, "Peshawar")]
CITY_EDGES = [(0, 1, 12), (0, 2, 27), (0, 3, 14), (0, 4, 31), (1, 2, 19),
              (2, 7, 16), (2, 3, 22), (3, 4, 14), (4, 6, 35), (4, 5, 38),
              (6, 5, 30), (2, 4, 26), (1, 3, 25)]

SECTOR_NAMES = [(0, "Alpha"), (1, "Bravo"), (2, "Charlie"), (3, "Delta"),
                (4, "Echo"), (5, "Foxtrot"), (6, "Golf"), (7, "Hotel")]
SECTOR_EDGES = [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (2, 3), (2, 5),
                (3, 6), (4, 7), (5, 6), (5, 7), (6, 7)]

DIRECTED_NAMES = [(0, "Enroll"), (1, "PayFees"), (2, "AttendClasses"),
                  (3, "TakeMidterm"), (4, "TakeFinal"), (5, "GetResult"),
                  (6, "Graduate")]
DIRECTED_EDGES = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (1, 2)]

CYCLE_NAMES = [(0, "A"), (1, "B"), (2, "C"), (3, "D"), (4, "E"), (5, "F")]
CYCLE_EDGES = [(0, 1), (1, 2), (2, 3), (3, 1), (4, 5)]

DEPENDS_NAMES = [(0, "Design"), (1, "Database"), (2, "Backend"), (3, "Frontend"),
                 (4, "Testing"), (5, "Deploy")]
DEPENDS_EDGES = [(0, 1), (0, 3), (1, 2), (3, 2), (2, 4), (4, 5)]

CAMPUS_NAMES = [(0, "Gate"), (1, "Library"), (2, "Cafe"), (3, "Lab"),
                (4, "Hostel"), (5, "Ground"), (6, "Auditorium")]
CAMPUS_EDGES = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (2, 5), (5, 6)]
CAMPUS_PARTS = [(0, 1), (0, 2), (1, 3), (2, 3), (4, 5)]

SCENARIOS = {}

SCENARIOS["stack_array"] = [
    scenario("undo_editor", "Undo stack for a text editor",
             "undo redo editor text typing command history stack lifo",
             ['"typed A"', '"typed B"', '"typed C"', '"typed D"'], "UndoStack", "string", 8),
    scenario("browser_back", "Browser back button history",
             "browser back button history page navigation stack lifo",
             ['"google.com"', '"youtube.com"', '"github.com"', '"nu.edu.pk"'],
             "HistoryStack", "string", 6),
    scenario("plate_warehouse", "Plate stack in a canteen",
             "plate canteen tray warehouse stack push pop lifo",
             [101, 102, 103, 104], "PlateStack", "int", 10),
    scenario("book_return", "Returned books pile in a library",
             "library book return pile stack push pop lifo shelf",
             [201, 202, 203, 204], "BookStack", "int", 12),
    scenario("parking_stack", "Cars in a single lane parking stack",
             "parking car lane stack push pop lifo overflow",
             [701, 702, 703, 704], "CarStack", "int", 6),
]

SCENARIOS["stack_linked"] = [
    scenario("call_log", "Call log stack with dynamic records",
             "call log stack linked list dynamic push pop lifo",
             ['"Ali"', '"Sara"', '"Bilal"', '"Hina"'], "CallStack", "string", 0),
    scenario("undo_dynamic", "Unlimited undo stack",
             "undo stack linked list unlimited dynamic editor",
             ['"save"', '"delete"', '"paste"', '"cut"'], "ActionStack", "string", 0),
    scenario("token_stack", "Token stack for a compiler",
             "token stack compiler linked list push pop peek underflow",
             [11, 22, 33, 44], "TokenStack", "int", 0),
]

SCENARIOS["queue_array"] = [
    scenario("bank_line", "Bank customer line",
             "bank customer queue line ticket service fifo wait",
             ['"Ali"', '"Sara"', '"Bilal"', '"Hina"'], "CustomerQueue", "string", 6),
    scenario("printer_jobs", "Printer job queue",
             "printer job queue spool document fifo waiting",
             [101, 102, 103, 104], "PrintQueue", "int", 8),
    scenario("canteen_line", "Canteen order queue",
             "canteen order queue line token fifo counter",
             [11, 12, 13, 14], "OrderQueue", "int", 10),
    scenario("railway_ticket", "Railway ticket counter queue",
             "railway ticket counter queue passenger fifo waiting",
             ['"P-101"', '"P-102"', '"P-103"', '"P-104"'], "TicketQueue", "string", 7),
    scenario("hospital_opd", "Hospital OPD token queue",
             "hospital opd patient queue token fifo doctor",
             [1, 2, 3, 4], "PatientQueue", "int", 12),
]

SCENARIOS["queue_linked"] = [
    scenario("call_center", "Call centre waiting queue",
             "call centre queue linked list waiting customer fifo",
             ['"Ali"', '"Sara"', '"Bilal"', '"Hina"'], "CallQueue", "string", 0),
    scenario("delivery_queue", "Courier delivery queue",
             "courier delivery parcel queue linked list fifo dispatch",
             [501, 502, 503, 504], "ParcelQueue", "int", 0),
    scenario("os_ready_queue", "Operating system ready queue",
             "operating system process ready queue scheduling fifo linked",
             [1001, 1002, 1003, 1004], "ProcessQueue", "int", 0),
]

SCENARIOS["deque_array"] = [
    scenario("playlist", "Music playlist with both end edits",
             "playlist song deque add front back remove music",
             ['"song1"', '"song2"', '"song3"', '"song4"'], "Playlist", "string", 8),
    scenario("sliding_window", "Sliding window of sensor readings",
             "sensor reading deque sliding window front back buffer",
             [31, 32, 33, 34], "SensorWindow", "int", 10),
    scenario("undo_redo", "Undo and redo history",
             "undo redo history deque front back editor actions",
             ['"cut"', '"paste"', '"bold"', '"italic"'], "HistoryDeque", "string", 9),
]

SCENARIOS["priority_queue"] = [
    scenario("hospital_triage", "Hospital emergency triage",
             "hospital emergency triage priority patient critical severity queue",
             ['"chest pain"', '"fracture"', '"fever"', '"accident"'], "TriageQueue", "string", 0),
    scenario("os_scheduler", "CPU scheduler by priority",
             "operating system scheduler cpu process priority preemptive queue",
             [1001, 1002, 1003, 1004], "PriorityScheduler", "int", 0),
    scenario("courier_express", "Courier express parcels with a priority queue",
             "courier parcel express priority delivery queue urgent",
             [501, 502, 503, 504], "DeliveryQueue", "int", 0),
]

SCENARIOS["list_singly"] = [
    scenario("student_records", "Student record list",
             "student record list insert delete search reverse linked list",
             [11, 22, 33, 44], "StudentList", "int", 0),
    scenario("bank_accounts", "Bank account list",
             "bank account list customer insert delete search linked list",
             ['"A-101"', '"A-102"', '"A-103"', '"A-104"'], "AccountList", "string", 0),
    scenario("inventory_list", "Warehouse inventory list",
             "warehouse inventory item list insert delete search linked",
             [9001, 9002, 9003, 9004], "InventoryList", "int", 0),
    scenario("contact_list", "Phone contact list",
             "contact phone list name insert delete search linked list",
             ['"Ali"', '"Sara"', '"Bilal"', '"Hina"'], "ContactList", "string", 0),
]

SCENARIOS["list_doubly"] = [
    scenario("browser_tabs", "Browser tabs walked both ways",
             "browser tab doubly linked list forward backward navigation",
             ['"home"', '"mail"', '"docs"', '"news"'], "TabList", "string", 0),
    scenario("music_tracks", "Music player next and previous",
             "music track doubly linked list next previous forward backward",
             ['"intro"', '"verse"', '"chorus"', '"outro"'], "TrackList", "string", 0),
    scenario("elevator_stops", "Elevator stop list",
             "elevator floor stop doubly linked list up down",
             [1, 4, 7, 10], "StopList", "int", 0),
]

SCENARIOS["list_circular"] = [
    scenario("josephus_game", "Josephus elimination game",
             "josephus circular linked list elimination counting game",
             ['"A"', '"B"', '"C"', '"D"'], "PlayerRing", "string", 0),
    scenario("round_robin", "Round robin process ring",
             "round robin circular list process scheduling ring",
             [1001, 1002, 1003, 1004], "ProcessRing", "int", 0),
    scenario("musical_chairs", "Musical chairs elimination",
             "musical chairs circular list elimination game players",
             ['"Ali"', '"Sara"', '"Bilal"', '"Hina"'], "ChairRing", "string", 0),
]

SCENARIOS["bst"] = [
    scenario("student_index", "Student roll number index",
             "bst binary search tree insert search delete inorder student roll",
             [50, 30, 70, 20], "BST", "int", 0),
    scenario("library_catalog", "Library catalogue by book code",
             "bst library book catalogue code insert search delete traversal",
             [500, 300, 700, 200], "CatalogTree", "int", 0),
    scenario("airport_callsigns", "Flight call sign index",
             "bst flight call sign index insert search delete level order",
             [500, 300, 700, 200], "FlightTree", "int", 0),
    scenario("inventory_tree", "Inventory item code tree",
             "bst inventory item code insert delete search height leaves",
             [40, 20, 60, 10], "InventoryTree", "int", 0),
]

SCENARIOS["avl"] = [
    scenario("flight_index", "Balanced flight index",
             "avl tree rotation ll rr lr rl balanced insert delete height",
             [30, 20, 10, 40], "AVLTree", "int", 0),
    scenario("dictionary_index", "Balanced dictionary index in an AVL tree",
             "avl dictionary word index balance rotation insert delete",
             [30, 20, 10, 40], "AVLTree", "int", 0),
    scenario("exam_marks", "Marks index with rotations shown",
             "avl marks index rotation ll rr lr rl balance factor",
             [40, 20, 60, 10], "AVLTree", "int", 0),
]

SCENARIOS["heap_max"] = [
    scenario("priority_dispatch", "Emergency dispatch by highest severity",
             "max heap priority dispatch emergency severity insert extract heapify",
             [45, 20, 30, 10], "MaxHeap", "int", 10),
    scenario("top_scores", "Top scores board",
             "max heap top score board highest insert extract heapsort",
             [88, 45, 92, 61], "ScoreHeap", "int", 12),
    scenario("cpu_load", "Highest load process first",
             "max heap cpu load process highest priority scheduler",
             [70, 40, 90, 55], "LoadHeap", "int", 10),
]

SCENARIOS["heap_min"] = [
    scenario("shortest_job", "Shortest job first scheduler",
             "min heap shortest job first scheduler smallest extract",
             [12, 5, 30, 8], "MinHeap", "int", 10),
    scenario("nearest_request", "Nearest request first",
             "min heap nearest distance request smallest priority",
             [9, 4, 17, 2], "NearestHeap", "int", 10),
    scenario("patient_vitals", "Lowest reading first monitor",
             "min heap monitor reading lowest vital smallest",
             [96, 88, 102, 91], "VitalHeap", "int", 12),
]

SCENARIOS["heap_sort"] = [
    scenario("marks_sort", "Marks sorted by heap sort",
             "heap sort heapsort marks ascending order array sift down bottom up", [72, 45, 90, 61],
             "MarkSorter", "int", 12),
    scenario("salary_sort", "Salary figures sorted by heap sort",
             "heap sort heapsort salary ascending order array sift down bottom up", [45000, 32000, 61000, 27000],
             "SalarySorter", "int", 12),
    scenario("delivery_time_sort", "Delivery times sorted by heap sort",
             "heap sort heapsort delivery time ascending order array sift down bottom up", [40, 15, 55, 25],
             "TimeSorter", "int", 12),
]

SCENARIOS["hash_chaining"] = [
    scenario("bank_account_lookup", "Bank account lookup by number",
             "hash table chaining bank account lookup collision bucket",
             [101, 205, 309, 413], "HashTable", "int", 11),
    scenario("student_roll_lookup", "Student roll lookup",
             "hash table chaining student roll search collision bucket",
             [101, 205, 309, 413], "StudentHash", "int", 11),
    scenario("word_frequency", "Word frequency in a document",
             "hash table chaining word frequency document collision",
             [17, 28, 39, 41], "WordHash", "int", 13),
]

SCENARIOS["hash_linear"] = [
    scenario("library_isbn", "Library ISBN lookup with linear probing",
             "hash table linear probing isbn library collision slot cluster",
             [101, 205, 309, 413], "HashTable", "int", 11),
    scenario("vehicle_registry", "Vehicle registration lookup",
             "hash table linear probing vehicle registration collision slot",
             [101, 212, 323, 434], "VehicleHash", "int", 13),
    scenario("phone_directory", "Phone directory linear probing",
             "hash table linear probing phone directory collision delete",
             [111, 222, 333, 444], "PhoneHash", "int", 11),
]

SCENARIOS["hash_quadratic"] = [
    scenario("cnic_records", "CNIC records with quadratic probing",
             "hash table quadratic probing cnic record collision slot",
             [121, 232, 343, 454], "CnicHash", "int", 11),
    scenario("exam_seats", "Exam seat lookup quadratic probing",
             "hash table quadratic probing exam seat collision slot",
             [131, 242, 353, 464], "SeatHash", "int", 13),
]

SCENARIOS["graph_matrix_bfs"] = [
    scenario("airspace_sectors", "Airspace sector network breadth first",
             "graph adjacency matrix bfs airspace sector reachable level",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 8, "setup": named(SECTOR_NAMES) + "\n" + edges(SECTOR_EDGES),
                    "start": 0}),
    scenario("campus_map", "Campus map breadth first",
             "graph adjacency matrix bfs campus building reachable level",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 7, "setup": named(CAMPUS_NAMES) + "\n" + edges(CAMPUS_EDGES),
                    "start": 0}),
    scenario("social_network_bfs", "Friend network breadth first",
             "graph adjacency matrix bfs friend network level distance",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 8, "setup": named(SECTOR_NAMES) + "\n" + edges(SECTOR_EDGES),
                    "start": 3}),
]

SCENARIOS["graph_list_bfs"] = [
    scenario("flight_routes", "Flight route network adjacency list",
             "graph adjacency list bfs flight route network level reachable",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 8, "setup": named(SECTOR_NAMES) + "\n" + edges(SECTOR_EDGES),
                    "start": 0}),
    scenario("metro_lines", "Metro station network adjacency list",
             "graph adjacency list bfs metro station line level reachable",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 7, "setup": named(CAMPUS_NAMES) + "\n" + edges(CAMPUS_EDGES),
                    "start": 0}),
]

SCENARIOS["graph_dfs"] = [
    scenario("sector_sweep", "Radar sweep depth first",
             "graph dfs depth first radar sweep sector discovery order",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 8, "setup": named(SECTOR_NAMES) + "\n" + edges(SECTOR_EDGES),
                    "start": 0, "start2": 7}),
    scenario("campus_dfs", "Campus connectivity depth first",
             "graph dfs depth first campus building discovery order",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 7, "setup": named(CAMPUS_NAMES) + "\n" + edges(CAMPUS_EDGES),
                    "start": 0, "start2": 4}),
]

SCENARIOS["graph_dfs_iterative"] = [
    scenario("maze_search", "Iterative DFS over a maze corridor graph",
             "graph dfs iterative stack maze corridor discovery order",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 8, "setup": named(SECTOR_NAMES) + "\n" + edges(SECTOR_EDGES),
                    "start": 0}),
    scenario("dependency_walk", "Iterative DFS on a dependency graph",
             "graph dfs iterative stack dependency walk discovery order",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 7, "setup": named(CAMPUS_NAMES) + "\n" + edges(CAMPUS_EDGES),
                    "start": 0}),
]

SCENARIOS["graph_dijkstra"] = [
    scenario("city_roads", "Cheapest road route between cities",
             "dijkstra shortest path weighted graph city road cost distance",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 8, "setup": named(CITY_NAMES) + "\n" + edges(CITY_EDGES, True),
                    "start": 0}),
    scenario("flight_costs", "Cheapest flight fare network",
             "dijkstra shortest path weighted flight fare cost route",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 8, "setup": named(CITY_NAMES) + "\n" + edges(CITY_EDGES, True),
                    "start": 3}),
]

SCENARIOS["graph_prim"] = [
    scenario("tower_coverage", "Minimum road cost to connect all sectors",
             "prim minimum spanning tree weighted graph tower coverage total cost",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 8, "setup": named(CITY_NAMES) + "\n" + edges(CITY_EDGES, True),
                    "start": 0}),
    scenario("campus_wiring", "Minimum cable to connect campus buildings",
             "prim minimum spanning tree cable campus building cost",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 8, "setup": named(CITY_NAMES) + "\n" + edges(CITY_EDGES, True),
                    "start": 2}),
]

SCENARIOS["graph_kruskal"] = [
    scenario("road_project", "Road project with Kruskal",
             "kruskal minimum spanning tree edge list union find road cost cycle",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 8, "m": 13,
                    "setup": named(CITY_NAMES) + "\n" + edges(CITY_EDGES, True)}),
    scenario("network_cabling", "Network cabling with Kruskal",
             "kruskal minimum spanning tree network cable building cost cycle",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 8, "m": 13,
                    "setup": named(CITY_NAMES) + "\n" + edges(CITY_EDGES, True)}),
]

SCENARIOS["graph_cycle"] = [
    scenario("course_prerequisites", "Circular course prerequisites",
             "cycle detection directed graph dfs depth first course prerequisite dag",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 6, "setup": named(CYCLE_NAMES) + "\n" + edges(CYCLE_EDGES)}),
    scenario("task_deadlock", "Task dependency deadlock",
             "cycle detection directed graph dfs depth first task dependency deadlock",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 6, "setup": named(CYCLE_NAMES) + "\n" + edges(CYCLE_EDGES)}),
]

SCENARIOS["graph_topological"] = [
    scenario("course_plan", "Study plan topological order",
             "topological sort dag course plan prerequisite indegree order",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 6, "setup": named(DEPENDS_NAMES) + "\n" + edges(DEPENDS_EDGES)}),
    scenario("build_order", "Project build order by topological sort",
             "topological sort dag build order dependency indegree",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 6, "setup": named(DEPENDS_NAMES) + "\n" + edges(DEPENDS_EDGES)}),
]

SCENARIOS["graph_components"] = [
    scenario("hostel_blocks", "Disconnected hostel blocks",
             "connected components undirected graph hostel block separate",
             [0, 1, 2, 3], "Graph", "int", 0,
             graph={"n": 7, "setup": named(CAMPUS_NAMES) + "\n" + edges(CAMPUS_PARTS)}),
]


# ---------------------------------------------------------------------------
# build
# ---------------------------------------------------------------------------

ORDER = ["stack_array", "stack_linked", "queue_array", "queue_linked", "deque_array",
         "priority_queue", "list_singly", "list_doubly", "list_circular", "bst", "avl",
         "heap_max", "heap_min", "hash_chaining", "hash_linear", "hash_quadratic",
         "graph_matrix_bfs", "graph_list_bfs", "graph_dfs", "graph_dfs_iterative",
         "graph_dijkstra", "graph_prim", "graph_kruskal", "graph_cycle",
         "graph_topological", "graph_components"]


GRAPH_EMPTY_MATRIX = """    bool isEmpty() {
        // A graph with no edges at all is reported as empty.
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                if (matrix[i][j] != 0) {
                    return false;
                }
            }
        }
        return true;
    }
};

int main() {"""

GRAPH_EMPTY_LIST = """    bool isEmpty() {
        // A graph with no edges at all is reported as empty.
        for (int i = 0; i < VERTICES; i++) {
            if (heads[i] != NULL) {
                return false;
            }
        }
        return true;
    }
};

int main() {"""

GRAPH_EMPTY_COST = """    bool isEmpty() {
        // A graph with no edges at all is reported as empty.
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                if (cost[i][j] != 0 && cost[i][j] != INF) {
                    return false;
                }
            }
        }
        return true;
    }
};

int main() {"""

GRAPH_EMPTY_EDGES = """    bool isEmpty() {
        // A graph with no edges at all is reported as empty.
        return edgeCount == 0;
    }
};

int main() {"""


def render(template_name, entry):
    text = TEMPLATES[template_name]
    if template_name.startswith("graph_"):
        if template_name == "graph_bfs_path":
            pass
        elif template_name == "graph_kruskal":
            text = text.replace("};\n\nint main() {", GRAPH_EMPTY_EDGES, 1)
        elif template_name in ("graph_dijkstra", "graph_prim"):
            text = text.replace("};\n\nint main() {", GRAPH_EMPTY_COST, 1)
        elif template_name == "graph_list_bfs":
            text = text.replace("};\n\nint main() {", GRAPH_EMPTY_LIST, 1)
        else:
            text = text.replace("};\n\nint main() {", GRAPH_EMPTY_MATRIX, 1)
        if template_name != "graph_bfs_path":
            text = text.replace("    {{SETUP}}\n",
                                "    {{SETUP}}\n"
                                '    cout << (graph.isEmpty() ? "Graph is empty" : "Graph has edges")'
                                " << endl;\n", 1)
    demo = list(entry["demo"])
    while len(demo) < 4:
        demo.append(demo[-1] if demo else 0)
    values = [str(value) for value in demo]
    graph = entry["graph"]
    missing = '"ZZZ"' if entry["type"] == "string" else "999"
    bulk = str(entry["demo"][3]) + " + i" if entry["type"] == "int" else str(entry["demo"][3])
    replacements = {
        "{{MISS}}": missing,
        "{{BULK}}": bulk,
        "{{MISS2}}": missing,
        "{{TITLE}}": entry["title"],
        "{{SCENARIO}}": "Scenario: " + entry["title"] + ". The structure itself is the "
                        "standard one the paper expects; rename the class and the data "
                        "to match the question.",
        "{{KEYWORDS}}": entry["keywords"],
        "{{CLASS}}": entry["cls"],
        "{{NODE}}": entry["cls"] + "Node",
        "{{TYPE}}": entry["type"],
        "{{CAP}}": str(entry["cap"] or 8),
        "{{EMPTY_VALUE}}": entry["empty"],
        "{{STRING_INCLUDE}}": "#include <string>" if entry["type"] == "string" else "",
        "{{N}}": str(graph.get("n", 8)),
        "{{M}}": str(graph.get("m", 12)),
        "{{START}}": str(graph.get("start", 0)),
        "{{START2}}": str(graph.get("start2", 1)),
        "{{SETUP}}": graph.get("setup", ""),
    }
    for number, value in enumerate(values, 1):
        replacements["{{D%d}}" % number] = value
    numbers = [number for number in (12, 5, 30, 8, 21, 3)]
    for number, value in enumerate(numbers, 1):
        replacements["{{S%d}}" % number] = str(value)
    for key, value in replacements.items():
        text = text.replace(key, value)
    # The KEYWORDS line goes first: the search reads line one of every file.
    lines = text.split("\n")
    for position, line in enumerate(lines[:4]):
        if line.startswith("// KEYWORDS:"):
            lines.insert(0, lines.pop(position))
            break
    return "\n".join(lines)


def build(only=None):
    files = []
    index = 0
    for name in ORDER:
        for entry in SCENARIOS.get(name, []):
            index += 1
            if only and only not in name:
                continue
            code = render(name, entry)
            filename = "%03d_%s_%s.cpp" % (index, name, entry["slug"])
            files.append((filename, code, entry))
    return files


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    jobs = build(only)
    os.makedirs(VAULT, exist_ok=True)
    if not only:
        # A full build owns the folder: stale files from older numbering go away,
        # otherwise two files share a number and the search picks the wrong one.
        for old in os.listdir(VAULT):
            if old.endswith(".cpp"):
                os.remove(os.path.join(VAULT, old))
    sys.path.insert(0, os.path.join(BASE, "Exam_AI"))
    import check as checker  # noqa: E402

    written, failures = 0, []
    for filename, code, entry in jobs:
        path = os.path.join(VAULT, filename)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(code)
        written += 1
        findings = checker.evaluate(code)
        estimate, _, _ = checker.score(findings)
        problems = [f for f in findings
                    if f["status"] in ("FAIL", "WARN")
                    and f["item"] not in ("compiler warnings (-Wall -Wextra)",)]
        if estimate < 10.0 or problems:
            failures.append((filename, round(estimate, 2), problems))
    print("written: %d files" % written)
    if not failures:
        print("every file scores 10.0 with no warnings")
        return 0
    print("failures: %d" % len(failures))
    for filename, estimate, problems in failures[:12]:
        print("  %-46s %.2f" % (filename, estimate))
        for problem in problems[:3]:
            print("      %-28s %s" % (problem["status"], problem["item"]))
    return 1


@template("list_merge_sorted")
def _list_merge_sorted():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

class {{NODE}} {
public:
    {{TYPE}} data;
    {{NODE}}* next;

    {{NODE}}({{TYPE}} value) {
        data = value;
        next = NULL;
    }
};

class {{CLASS}} {
private:
    {{NODE}}* head;
    int count;

public:
    {{CLASS}}() {
        // A sorted list is kept in ascending order at all times.
        head = NULL;
        count = 0;
    }

    ~{{CLASS}}() {
        while (head != NULL) {
            {{NODE}}* old = head;
            head = head->next;
            delete old;
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertSorted({{TYPE}} value) {
        {{NODE}}* fresh = new {{NODE}}(value);
        if (head == NULL || value < head->data) {
            fresh->next = head;
            head = fresh;
            count++;
            return;
        }
        {{NODE}}* walk = head;
        while (walk->next != NULL && walk->next->data < value) {
            walk = walk->next;
        }
        fresh->next = walk->next;
        walk->next = fresh;
        count++;
    }

    void insertRaw({{TYPE}} value) {
        // Used by main() to build the two input lists in the paper's order.
        {{NODE}}* fresh = new {{NODE}}(value);
        fresh->next = head;
        head = fresh;
        count++;
    }

    {{NODE}}* getHead() {
        return head;
    }

    void setHead({{NODE}}* node) {
        head = node;
    }

    static {{NODE}}* merge({{NODE}}* first, {{NODE}}* second) {
        // Walk both lists once, always taking the smaller front node.
        {{NODE}}* merged = NULL;
        {{NODE}}* tail = NULL;
        while (first != NULL && second != NULL) {
            {{NODE}}* pick = NULL;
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
        {{NODE}}* rest = (first != NULL) ? first : second;
        if (merged == NULL) {
            return rest;
        }
        tail->next = rest;
        return merged;
    }

    void sortList() {
        // Simple insertion rebuild, used when the input arrived unsorted.
        {{NODE}}* sorted = NULL;
        {{NODE}}* walk = head;
        while (walk != NULL) {
            {{NODE}}* nextNode = walk->next;
            if (sorted == NULL || walk->data < sorted->data) {
                walk->next = sorted;
                sorted = walk;
            } else {
                {{NODE}}* spot = sorted;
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

    void remove({{TYPE}} value) {
        {{NODE}}* walk = head;
        {{NODE}}* previous = NULL;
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
        {{NODE}}* walk = head;
        while (walk != NULL) {
            cout << walk->data << " -> ";
            walk = walk->next;
        }
        cout << "NULL" << endl;
    }
};

int main() {
    {{CLASS}} first;
    {{CLASS}} second;

    first.insertSorted({{D1}});
    first.insertSorted({{D2}});
    second.insertSorted({{D3}});
    second.insertSorted({{D4}});

    cout << "First  : ";
    first.display();
    cout << "Second : ";
    second.display();

    {{CLASS}} merged;
    merged.setHead({{CLASS}}::merge(first.getHead(), second.getHead()));
    first.setHead(NULL);
    second.setHead(NULL);
    cout << "Merged : ";
    merged.display();

    system("pause");
    return 0;
}
'''


@template("list_loop_start")
def _list_loop_start():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

class {{NODE}} {
public:
    {{TYPE}} data;
    {{NODE}}* next;

    {{NODE}}({{TYPE}} value) {
        data = value;
        next = NULL;
    }
};

class {{CLASS}} {
private:
    {{NODE}}* head;
    int count;

public:
    {{CLASS}}() {
        // Floyd's method uses two pointers walking at different speeds.
        head = NULL;
        count = 0;
    }

    ~{{CLASS}}() {
        while (count > 0 && head != NULL) {
            {{NODE}}* old = head;
            head = head->next;
            delete old;
            count--;
        }
    }

    bool isEmpty() {
        return head == NULL;
    }

    void insertEnd({{TYPE}} value) {
        {{NODE}}* fresh = new {{NODE}}(value);
        if (head == NULL) {
            head = fresh;
        } else {
            {{NODE}}* walk = head;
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
        {{NODE}}* target = head;
        for (int i = 1; i < position; i++) {
            target = target->next;
        }
        {{NODE}}* last = head;
        while (last->next != NULL) {
            last = last->next;
        }
        last->next = target;
    }

    bool hasLoop() {
        {{NODE}}* slow = head;
        {{NODE}}* fast = head;
        while (fast != NULL && fast->next != NULL) {
            slow = slow->next;
            fast = fast->next->next;
            if (slow == fast) {
                return true;
            }
        }
        return false;
    }

    {{NODE}}* loopStart() {
        // Once the pointers meet, restart one at head: they meet at the entry.
        {{NODE}}* slow = head;
        {{NODE}}* fast = head;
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
        {{NODE}}* entry = loopStart();
        if (entry == NULL) {
            return 0;
        }
        {{NODE}}* walk = entry->next;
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
        {{NODE}}* walk = head;
        for (int i = 0; i < count; i++) {
            cout << walk->data << " -> ";
            walk = walk->next;
        }
        cout << "NULL" << endl;
    }
};

int main() {
    {{CLASS}} list;

    list.insertEnd({{D1}});
    list.insertEnd({{D2}});
    list.insertEnd({{D3}});
    list.insertEnd({{D4}});
    list.insertEnd(50);
    list.display();

    cout << "Loop present: " << (list.hasLoop() ? "yes" : "no") << endl;

    list.createLoop(2);
    cout << "Loop present after linking: " << (list.hasLoop() ? "yes" : "no") << endl;

    {{NODE}}* entry = list.loopStart();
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
'''


@template("hash_double")
def _hash_double():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int TABLE_SIZE = {{CAP}};
const int EMPTY = -1;
const int DELETED = -2;

class {{CLASS}} {
private:
    int table[TABLE_SIZE];
    int count;

    int hashOne(int key) {
        return key % TABLE_SIZE;
    }

    int hashTwo(int key) {
        // The second hash must never return 0, or the probe would not move.
        int step = 1 + (key % (TABLE_SIZE - 1));
        return step;
    }

public:
    {{CLASS}}() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            table[i] = EMPTY;
        }
        count = 0;
    }

    bool isFull() {
        return count == TABLE_SIZE;
    }

    void insert(int key) {
        if (isFull()) {
            cout << "Hash table overflow: no free slot for " << key << endl;
            return;
        }
        int home = hashOne(key);
        int step = hashTwo(key);
        for (int attempt = 0; attempt < TABLE_SIZE; attempt++) {
            int index = (home + attempt * step) % TABLE_SIZE;
            if (table[index] == key) {
                cout << "Duplicate key not inserted: " << key << endl;
                return;
            }
            if (table[index] == EMPTY || table[index] == DELETED) {
                table[index] = key;
                count++;
                return;
            }
        }
        cout << "Hash table overflow: no slot found for " << key << endl;
    }

    bool search(int key) {
        int home = hashOne(key);
        int step = hashTwo(key);
        for (int attempt = 0; attempt < TABLE_SIZE; attempt++) {
            int index = (home + attempt * step) % TABLE_SIZE;
            if (table[index] == key) {
                return true;
            }
            if (table[index] == EMPTY) {
                return false;
            }
        }
        return false;
    }

    void remove(int key) {
        int home = hashOne(key);
        int step = hashTwo(key);
        for (int attempt = 0; attempt < TABLE_SIZE; attempt++) {
            int index = (home + attempt * step) % TABLE_SIZE;
            if (table[index] == key) {
                table[index] = DELETED;
                count--;
                return;
            }
            if (table[index] == EMPTY) {
                break;
            }
        }
        cout << "Key not found in the table: " << key << endl;
    }

    double loadFactor() {
        return (double)count / TABLE_SIZE;
    }

    void display() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            cout << "Slot " << i << ": ";
            if (table[i] == EMPTY) {
                cout << "empty";
            } else if (table[i] == DELETED) {
                cout << "deleted";
            } else {
                cout << table[i];
            }
            cout << endl;
        }
        cout << "Items: " << count << "  Load factor: " << loadFactor() << endl;
    }
};

int main() {
    {{CLASS}} table;

    table.insert({{D1}});
    table.insert({{D2}});
    table.insert({{D3}});
    table.insert({{D4}});
    table.insert({{D1}} + TABLE_SIZE);
    table.display();

    cout << "Search " << {{D2}} << ": " << (table.search({{D2}}) ? "found" : "not found") << endl;
    table.remove({{D2}});
    cout << "Search after delete: " << (table.search({{D2}}) ? "found" : "not found") << endl;
    table.remove(777);
    table.display();

    system("pause");
    return 0;
}
'''


@template("graph_bfs_path")
def _graph_bfs_path():
    return r'''// {{TITLE}}
// {{SCENARIO}}
// KEYWORDS: {{KEYWORDS}}
#include <iostream>
{{STRING_INCLUDE}}
using namespace std;

const int VERTICES = {{N}};

class {{CLASS}} {
private:
    int matrix[VERTICES][VERTICES];
    string names[VERTICES];

public:
    {{CLASS}}() {
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                matrix[i][j] = 0;
            }
            names[i] = "";
        }
    }

    bool isEmpty() {
        // A graph with no edges at all is reported as empty.
        for (int i = 0; i < VERTICES; i++) {
            for (int j = 0; j < VERTICES; j++) {
                if (matrix[i][j] != 0) {
                    return false;
                }
            }
        }
        return true;
    }

    void setName(int index, string name) {
        if (index < 0 || index >= VERTICES) {
            cout << "Vertex not found: index out of range" << endl;
            return;
        }
        names[index] = name;
    }

    void addEdge(int from, int to) {
        if (from < 0 || to < 0 || from >= VERTICES || to >= VERTICES) {
            cout << "Vertex not found: edge endpoint out of range" << endl;
            return;
        }
        matrix[from][to] = 1;
        matrix[to][from] = 1;
    }

    void shortestPath(int start, int goal) {
        // BFS stores the parent of every vertex, so the path can be rebuilt.
        if (start < 0 || goal < 0 || start >= VERTICES || goal >= VERTICES) {
            cout << "Vertex not found: start or goal out of range" << endl;
            return;
        }
        bool visited[VERTICES];
        int parent[VERTICES];
        int distance[VERTICES];
        for (int i = 0; i < VERTICES; i++) {
            visited[i] = false;
            parent[i] = -1;
            distance[i] = -1;
        }
        int queue[VERTICES];
        int front = 0;
        int rear = 0;
        visited[start] = true;
        distance[start] = 0;
        queue[rear] = start;
        rear++;

        while (front < rear) {
            int current = queue[front];
            front++;
            for (int next = 0; next < VERTICES; next++) {
                if (matrix[current][next] == 1 && !visited[next]) {
                    visited[next] = true;
                    parent[next] = current;
                    distance[next] = distance[current] + 1;
                    queue[rear] = next;
                    rear++;
                }
            }
        }
        if (!visited[goal]) {
            cout << "No path found from " << names[start] << " to " << names[goal] << endl;
            return;
        }
        showPath(goal, parent, distance[goal]);
    }

    void showPath(int goal, int parent[], int hops) {
        cout << "Shortest path (" << hops << " hops): ";
        int chain[VERTICES];
        int length = 0;
        int walk = goal;
        while (walk != -1 && length < VERTICES) {
            chain[length] = walk;
            length++;
            walk = parent[walk];
        }
        for (int i = length - 1; i >= 0; i--) {
            cout << names[chain[i]];
            if (i > 0) {
                cout << " -> ";
            }
        }
        cout << endl;
    }

    void display() {
        cout << "Adjacency matrix:" << endl;
        for (int i = 0; i < VERTICES; i++) {
            cout << names[i] << " ";
            for (int j = 0; j < VERTICES; j++) {
                cout << matrix[i][j] << " ";
            }
            cout << endl;
        }
    }
};

int main() {
    {{CLASS}} graph;
    {{SETUP}}
    cout << (graph.isEmpty() ? "Graph is empty" : "Graph has edges") << endl;

    graph.display();
    graph.shortestPath({{START}}, {{START2}});
    graph.shortestPath({{START}}, 99);

    system("pause");
    return 0;
}
'''


# --- extra scenarios: more wording, more topics -----------------------------

def add(name, *entries):
    SCENARIOS.setdefault(name, []).extend(entries)


def g(scenario_entry, n, setup, start=0, start2=1, m=12):
    scenario_entry["graph"] = {"n": n, "setup": setup, "start": start,
                               "start2": start2, "m": m}
    return scenario_entry


add("stack_array",
    scenario("file_explorer", "Folder navigation history",
             "folder navigation history stack back push pop path explorer",
             ['"C:/"', '"C:/docs"', '"C:/docs/ds"', '"C:/pics"'], "NavStack", "string", 7),
    scenario("warehouse_crates", "Crate stack with capacity five",
             "warehouse crate stack capacity overflow lifo loading",
             [31, 32, 33, 34], "CrateStack", "int", 5))

add("stack_linked",
    scenario("game_menu_back", "Back stack for a game menu",
             "game menu back stack dynamic linked list navigation",
             ['"main"', '"play"', '"settings"', '"scores"'], "MenuStack", "string", 0))

add("stack_balanced",
    scenario("compiler_brackets", "Bracket validation in a compiler",
             "bracket parentheses validation balanced expression compiler stack",
             ['"(a+b)*c"', '"((a+b)"', '"{a+[b*(c)]}"', '")a+b("'], "BracketChecker", "int", 20),
    scenario("code_blocks", "Code block bracket check",
             "bracket brace validation balanced code block stack expression",
             ['"{x}"', '"([{}])"', '"([)]"', '"((("'], "BlockChecker", "int", 20))

add("stack_infix_postfix",
    scenario("calculator_conversion", "Infix to postfix for a calculator",
             "infix postfix conversion expression operator precedence stack",
             ['"a+b*c"', '"(a+b)*c"', '"a*b+c/d"', '"a-b-c"'], "Converter", "int", 20),
    scenario("lab_conversion", "Expression conversion lab task",
             "infix postfix conversion stack precedence parentheses expression",
             ['"a+b"', '"a*b-c"', '"(a+b)*(c-d)"', '"a/b+c"'], "PostfixConverter", "int", 20))

add("stack_postfix_eval",
    scenario("postfix_calculator", "Postfix calculator",
             "postfix evaluation expression stack operand operator calculator",
             ['"23+"', '"23*4+"', '"52/"', '"93-2*"'], "Evaluator", "int", 20),
    scenario("expression_marks", "Expression evaluation task",
             "postfix evaluation stack operand operator expression result",
             ['"34+"', '"56*"', '"82-"', '"74/2+"'], "PostfixEvaluator", "int", 20))

add("queue_array",
    scenario("courier_parcels", "Courier parcel counter queue",
             "courier parcel queue fifo counter dispatch waiting",
             [301, 302, 303, 304], "ParcelQueue", "int", 9),
    scenario("car_wash", "Car wash service line",
             "car wash queue line service fifo waiting vehicle",
             ['"LEB-1234"', '"LEB-5678"', '"FSD-1111"', '"FSD-2222"'], "CarQueue", "string", 7))

add("queue_linked",
    scenario("print_spooler", "Print spooler queue",
             "print spooler queue document jobs fifo printer linked list",
             [701, 702, 703, 704], "SpoolQueue", "int", 0))

add("queue_two_stacks",
    scenario("queue_lab", "Queue built from two stacks",
             "queue two stacks enqueue dequeue fifo implementation lab",
             [11, 22, 33, 44], "TwoStackQueue", "int", 10),
    scenario("customer_line_two_stacks", "Customer line with two stacks",
             "queue two stacks customer line fifo enqueue dequeue",
             ['"Ali"', '"Sara"', '"Bilal"', '"Hina"'], "TwoStackQueue", "string", 10))

add("deque_array",
    scenario("undo_buffer", "Undo and redo buffer",
             "undo redo buffer deque front back editor action",
             ['"type"', '"delete"', '"paste"', '"format"'], "UndoBuffer", "string", 8))

add("priority_queue",
    scenario("ward_triage", "Ward triage by severity code",
             "ward triage severity priority patient queue emergency",
             [101, 102, 103, 104], "WardQueue", "int", 0))

add("list_singly",
    scenario("employee_list", "Employee record list",
             "employee record list insert delete search employee id linked",
             [1001, 1002, 1003, 1004], "EmployeeList", "int", 0),
    scenario("book_list", "Library book list",
             "book list library insert delete search title linked list",
             ['"DS"', '"COAL"', '"OOP"', '"Maths"'], "BookList", "string", 0))

add("list_doubly",
    scenario("image_gallery", "Image gallery next and previous",
             "image gallery next previous doubly linked list navigation",
             ['"img1"', '"img2"', '"img3"', '"img4"'], "GalleryList", "string", 0))

add("list_circular",
    scenario("token_ring", "Token ring network",
             "token ring circular linked list round robin network",
             [1, 2, 3, 4], "TokenRing", "int", 0))

add("list_merge_sorted",
    scenario("merge_marks", "Merge two sorted marks lists",
             "merge two sorted linked lists marks ascending combine",
             [10, 30, 20, 40], "MarksList", "int", 0),
    scenario("merge_prices", "Merge two sorted price lists",
             "merge two sorted lists prices ascending linked combine",
             [15, 35, 25, 45], "PriceList", "int", 0))

add("list_loop_start",
    scenario("roll_list_loop", "Loop in a roll number list",
             "detect loop cycle start floyd linked list roll numbers",
             [11, 22, 33, 44], "RollList", "int", 0),
    scenario("corrupt_list", "Corrupted list with a loop",
             "loop detection cycle start corrupted linked list pointer",
             [101, 102, 103, 104], "CorruptList", "int", 0))

add("bst",
    scenario("employee_tree", "Employee id search tree",
             "bst employee id insert search delete tree traversal",
             [60, 40, 80, 30], "EmployeeTree", "int", 0),
    scenario("word_tree", "Word index tree",
             "bst word index insert search delete traversal dictionary",
             [60, 40, 80, 30], "WordTree", "int", 0))

add("avl",
    scenario("employee_balanced", "Balanced employee index",
             "avl employee index balance rotation insert delete height",
             [50, 30, 70, 20], "EmployeeIndex", "int", 0))

add("heap_max",
    scenario("auction_bids", "Highest bid auction heap",
             "max heap auction highest bid insert extract heapsort",
             [150, 90, 210, 60], "BidHeap", "int", 10))

add("heap_min",
    scenario("waiting_time", "Shortest waiting time first",
             "min heap waiting time shortest service priority",
             [14, 3, 22, 7], "WaitHeap", "int", 10))

add("heap_sort",
    scenario("lab_marks_sort", "Lab marks sorted by heap sort",
             "heap sort heapsort lab marks ascending order array sift down bottom up",
             [88, 42, 76, 55], "LabSorter", "int", 12))

add("hash_chaining",
    scenario("vehicle_records", "Vehicle record lookup",
             "hash table chaining vehicle record collision bucket search",
             [101, 205, 309, 413], "VehicleHash", "int", 11),
    scenario("course_codes", "Course code lookup",
             "hash table chaining course code lookup collision bucket",
             [101, 205, 309, 413], "CourseHash", "int", 13))

add("hash_linear",
    scenario("roll_probing", "Student roll probing",
             "hash table linear probing student roll collision slot cluster",
             [104, 215, 326, 437], "RollHash", "int", 11),
    scenario("cnic_probing", "CNIC probing",
             "hash table linear probing cnic collision slot delete search",
             [117, 228, 339, 441], "CnicHash", "int", 13))

add("hash_quadratic",
    scenario("book_code_probing", "Book code quadratic probing",
             "hash table quadratic probing book code collision slot",
             [141, 252, 363, 474], "BookHash", "int", 11))

add("hash_double",
    scenario("double_hashing_lab", "Double hashing lab task",
             "double hashing second hash function probe collision table",
             [151, 262, 373, 484], "DoubleHash", "int", 11),
    scenario("employee_double", "Employee record with double hashing",
             "double hashing employee record probe collision table",
             [161, 272, 383, 494], "EmployeeHash", "int", 13))

add("graph_matrix_bfs",
    scenario("city_map_bfs", "City map breadth first",
             "graph adjacency matrix bfs city map level reachable",
             [0, 1, 2, 3], "Graph", "int", 0))

add("graph_list_bfs",
    scenario("friends_list", "Friend network adjacency list",
             "graph adjacency list bfs friend network level reachable",
             [0, 1, 2, 3], "Graph", "int", 0))

add("graph_bfs_path",
    g(scenario("sector_hops", "Fewest hops between sectors",
               "bfs shortest path parent hops path graph sectors route",
               [0, 1, 2, 3], "Graph", "int", 0),
      n=8, setup=named(SECTOR_NAMES) + "\n" + edges(SECTOR_EDGES), start=0, start2=6),
    g(scenario("delivery_hops", "Fewest hops for a delivery",
               "bfs shortest path parent hops delivery route graph",
               [0, 1, 2, 3], "Graph", "int", 0),
      n=7, setup=named(CAMPUS_NAMES) + "\n" + edges(CAMPUS_EDGES), start=0, start2=6))

add("graph_dfs",
    scenario("maze_dfs", "Maze search depth first",
             "graph dfs depth first maze path discovery order",
             [0, 1, 2, 3], "Graph", "int", 0))

add("graph_dfs_iterative",
    scenario("sector_stack_walk", "Iterative DFS over the sector graph",
             "graph dfs iterative stack sector discovery order",
             [0, 1, 2, 3], "Graph", "int", 0))

add("graph_dijkstra",
    g(scenario("delivery_cost", "Cheapest delivery route",
               "dijkstra shortest path weighted delivery cost route graph",
               [0, 1, 2, 3], "Graph", "int", 0),
      n=8, setup=named(CITY_NAMES) + "\n" + edges(CITY_EDGES, True), start=1),
    g(scenario("bus_fare", "Cheapest bus fare route",
               "dijkstra shortest path weighted bus fare route cheapest",
               [0, 1, 2, 3], "Graph", "int", 0),
      n=8, setup=named(CITY_NAMES) + "\n" + edges(CITY_EDGES, True), start=2))

add("graph_prim",
    g(scenario("village_electricity", "Electricity poles to connect villages",
               "prim minimum spanning tree village electricity cost connect",
               [0, 1, 2, 3], "Graph", "int", 0),
      n=8, setup=named(CITY_NAMES) + "\n" + edges(CITY_EDGES, True), start=4))

add("graph_kruskal",
    g(scenario("campus_fibre", "Campus fibre with Kruskal",
               "kruskal minimum spanning tree fibre campus cycle cost",
               [0, 1, 2, 3], "Graph", "int", 0),
      n=8, setup=named(CITY_NAMES) + "\n" + edges(CITY_EDGES, True), m=13))

add("graph_cycle",
    g(scenario("prereq_cycle", "Circular prerequisites",
               "cycle detection directed graph dfs depth first prerequisite circular dag",
               [0, 1, 2, 3], "Graph", "int", 0),
      n=6, setup=named(CYCLE_NAMES) + "\n" + edges(CYCLE_EDGES)))

add("graph_topological",
    g(scenario("course_sequence", "Course sequence plan",
               "topological sort course sequence prerequisite indegree dag",
               [0, 1, 2, 3], "Graph", "int", 0),
      n=6, setup=named(DEPENDS_NAMES) + "\n" + edges(DEPENDS_EDGES)))

add("graph_components",
    g(scenario("island_groups", "Separate island groups",
               "connected components island groups undirected graph separate",
               [0, 1, 2, 3], "Graph", "int", 0),
      n=7, setup=named(CAMPUS_NAMES) + "\n" + edges(CAMPUS_PARTS)))

ORDER = ["stack_array", "stack_linked", "stack_balanced", "stack_infix_postfix",
         "stack_postfix_eval", "queue_array", "queue_linked", "queue_two_stacks",
         "deque_array", "priority_queue", "list_singly", "list_doubly", "list_circular",
         "list_merge_sorted", "list_loop_start", "bst", "avl", "heap_max", "heap_min",
         "heap_sort", "hash_chaining", "hash_linear", "hash_quadratic", "hash_double",
         "graph_matrix_bfs", "graph_list_bfs", "graph_bfs_path", "graph_dfs",
         "graph_dfs_iterative", "graph_dijkstra", "graph_prim", "graph_kruskal",
         "graph_cycle", "graph_topological", "graph_components"]

if __name__ == "__main__":
    sys.exit(main())
