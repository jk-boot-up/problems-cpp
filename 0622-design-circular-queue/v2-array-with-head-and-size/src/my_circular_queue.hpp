#pragma once

#include <iterator>
#include <vector>

class MyCircularQueue {
    std::vector<int> data;
    int head = 0;
    int size = 0;

public:
    explicit MyCircularQueue(int k) { data = std::vector<int>(k); }

    bool enQueue(int value) {
        if (isFull()) return false;
        data[(head + size) % std::ssize(data)] = value;
        ++size;
        return true;
    }

    bool deQueue() {
        if (isEmpty()) return false;
        head = (head + 1) % std::ssize(data);
        --size;
        return true;
    }

    int Front() { return isEmpty() ? -1 : data[head]; }

    int Rear() { return isEmpty() ? -1 : data[(head + size - 1) % std::ssize(data)]; }

    bool isEmpty() { return size == 0; }

    bool isFull() { return size == std::ssize(data); }
};
