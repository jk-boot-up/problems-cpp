#pragma once

class MyCircularQueue {
    struct Node {
        int value = 0;
        Node* next = nullptr;

        explicit Node(int value) : value(value) {}
    };

    int capacity = 0;
    Node* head = nullptr;
    Node* tail = nullptr;
    int size = 0;

public:
    explicit MyCircularQueue(int k) { capacity = k; }

    bool enQueue(int value) {
        if (isFull()) return false;
        Node* node = new Node(value);
        if (size++ == 0) head = node;
        else tail->next = node;
        tail = node;
        return true;
    }

    bool deQueue() {
        if (isEmpty()) return false;
        head = head->next;
        --size;
        return true;
    }

    int Front() { return isEmpty() ? -1 : head->value; }

    int Rear() { return isEmpty() ? -1 : tail->value; }

    bool isEmpty() { return size == 0; }

    bool isFull() { return size == capacity; }
};
