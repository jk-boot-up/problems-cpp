#pragma once

#include <deque>
#include <iterator>

class MyStack {
    std::deque<int> queue;
    std::deque<int> helper;
    int top_ = 0;

public:
    void push(int x) {
        queue.push_back(x);
        top_ = x;
    }

    int pop() {
        while (std::ssize(queue) > 1) {
            top_ = queue.front();
            queue.pop_front();
            helper.push_back(top_);
        }
        int last = queue.front();
        queue.pop_front();
        std::deque<int> t = queue;
        queue = helper;
        helper = t;
        return last;
    }

    int top() { return top_; }

    bool empty() { return queue.empty(); }
};
