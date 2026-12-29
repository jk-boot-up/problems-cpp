#pragma once

#include <algorithm>
#include <stack>

class MinStack {
    struct Entry {
        int value;
        int min;
    };

    std::stack<Entry> stack;

public:
    void push(int val) {
        int min = stack.empty() ? val : std::min(val, stack.top().min);
        stack.push(Entry{val, min});
    }

    void pop() { stack.pop(); }

    int top() { return stack.top().value; }

    int getMin() { return stack.top().min; }
};
