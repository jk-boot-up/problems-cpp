#pragma once

#include <memory>
#include <utility>

class MyCircularQueue {
    struct Node {
        int value;
        std::unique_ptr<Node> next;

        explicit Node(int value) : value(value) {}
    };

    int capacity;
    std::unique_ptr<Node> head;  // every node owns the next one
    Node* tail = nullptr;
    int size = 0;

public:
    explicit MyCircularQueue(int k) : capacity(k) {}

    bool enQueue(int value) {
        if (isFull()) return false;
        auto node = std::make_unique<Node>(value);
        Node* last = node.get();
        if (size++ == 0) head = std::move(node);
        else tail->next = std::move(node);
        tail = last;
        return true;
    }

    bool deQueue() {
        if (isEmpty()) return false;
        head = std::move(head->next);  // frees the old head
        --size;
        return true;
    }

    int Front() const { return isEmpty() ? -1 : head->value; }

    int Rear() const { return isEmpty() ? -1 : tail->value; }

    bool isEmpty() const { return size == 0; }

    bool isFull() const { return size == capacity; }
};
