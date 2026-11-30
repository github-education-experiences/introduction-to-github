// KEYWORDS: queue using two stacks deque double ended queue priority queue ticket counter simulation round robin
#include <iostream>
#include <string>

class Deque {
private:
    int items[100];
    int front;
    int rear;
    int count;

public:
    Deque() {
        front = 0;
        rear = -1;
        count = 0;
    }

    bool isEmpty() const {
        return count == 0;
    }

    bool isFull() const {
        return count == 100;
    }

    void pushBack(int value) {
        if (isFull()) {
            return;
        }
        rear = (rear + 1) % 100;
        items[rear] = value;
        count++;
    }

    void pushFront(int value) {
        if (isFull()) {
            return;
        }
        front = (front - 1 + 100) % 100;
        items[front] = value;
        count++;
    }

    int popFront() {
        if (isEmpty()) {
            return -1;
        }
        int value = items[front];
        front = (front + 1) % 100;
        count--;
        return value;
    }

    int popBack() {
        if (isEmpty()) {
            return -1;
        }
        int value = items[rear];
        rear = (rear - 1 + 100) % 100;
        count--;
        return value;
    }

    void display() const {
        std::cout << "Deque front -> ";
        int index = front;
        for (int i = 0; i < count; i++) {
            std::cout << items[index] << " ";
            index = (index + 1) % 100;
        }
        std::cout << "<- back" << std::endl;
    }
};

class QueueUsingStacks {
private:
    int input[100];
    int inputTop;
    int output[100];
    int outputTop;

public:
    QueueUsingStacks() {
        inputTop = -1;
        outputTop = -1;
    }

    void enqueue(int value) {
        if (inputTop < 99) {
            inputTop++;
            input[inputTop] = value;
        }
    }

    int dequeue() {
        if (outputTop == -1) {
            while (inputTop >= 0) {
                outputTop++;
                output[outputTop] = input[inputTop];
                inputTop--;
            }
        }
        if (outputTop == -1) {
            return -1;
        }
        int value = output[outputTop];
        outputTop--;
        return value;
    }

    bool isEmpty() const {
        return inputTop == -1 && outputTop == -1;
    }
};

class PriorityQueue {
private:
    int values[100];
    int priorities[100];
    int count;

public:
    PriorityQueue() {
        count = 0;
    }

    void insert(int value, int priority) {
        if (count >= 100) {
            return;
        }
        int position = count;
        while (position > 0 && priorities[position - 1] < priority) {
            values[position] = values[position - 1];
            priorities[position] = priorities[position - 1];
            position--;
        }
        values[position] = value;
        priorities[position] = priority;
        count++;
    }

    int removeHighest() {
        if (count == 0) {
            return -1;
        }
        int value = values[0];
        for (int i = 0; i < count - 1; i++) {
            values[i] = values[i + 1];
            priorities[i] = priorities[i + 1];
        }
        count--;
        return value;
    }

    void display() const {
        std::cout << "Priority queue (value:priority): ";
        for (int i = 0; i < count; i++) {
            std::cout << values[i] << ":" << priorities[i] << " ";
        }
        std::cout << std::endl;
    }
};

void ticketCounter(int serviceTime[], int customers) {
    int queue[100];
    for (int i = 0; i < customers; i++) {
        queue[i] = i + 1;
    }
    int front = 0;
    int rear = customers;
    int clock = 0;
    int totalWait = 0;
    std::cout << "Ticket counter simulation:" << std::endl;
    while (front < rear) {
        int customer = queue[front];
        front++;
        totalWait += clock;
        std::cout << "  customer " << customer << " served at time " << clock << std::endl;
        clock += serviceTime[customer - 1];
    }
    std::cout << "Average wait: " << totalWait / customers << " minutes" << std::endl;
}

int main() {
    Deque deque;
    deque.pushBack(10);
    deque.pushBack(20);
    deque.pushFront(5);
    deque.pushFront(1);
    deque.display();
    std::cout << "popFront: " << deque.popFront() << std::endl;
    std::cout << "popBack : " << deque.popBack() << std::endl;
    deque.display();

    QueueUsingStacks queue;
    queue.enqueue(1);
    queue.enqueue(2);
    queue.enqueue(3);
    std::cout << "Queue from two stacks: ";
    while (!queue.isEmpty()) {
        std::cout << queue.dequeue() << " ";
    }
    std::cout << std::endl;

    PriorityQueue priority;
    priority.insert(101, 2);
    priority.insert(102, 5);
    priority.insert(103, 1);
    priority.insert(104, 4);
    priority.display();
    std::cout << "Serving customers by priority:" << std::endl;
    while (true) {
        int value = priority.removeHighest();
        if (value == -1) {
            break;
        }
        std::cout << "  customer " << value << std::endl;
    }

    int serviceTime[4] = {5, 3, 4, 2};
    ticketCounter(serviceTime, 4);

    system("pause");
    return 0;
}
