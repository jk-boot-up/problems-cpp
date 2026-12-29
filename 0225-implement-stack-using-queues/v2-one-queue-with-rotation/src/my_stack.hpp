#pragma once

#include <iterator>
#include <queue>

class MyStack {
    std::queue<int> queue;

public:
    void push(int x) {
        queue.push(x);
        for (int i = 1; i < std::ssize(queue); ++i) {
            const int front = queue.front();
            queue.pop();
            queue.push(front);
        }
    }

    int pop() {
        const int front = queue.front();
        queue.pop();
        return front;
    }

    int top() { return queue.front(); }

    bool empty() { return queue.empty(); }
};
