#pragma once

#include <stack>

class MyQueue {
    std::stack<int> stack;
    std::stack<int> helper;

public:
    void push(int x) {
        while (!stack.empty()) {
            helper.push(stack.top());
            stack.pop();
        }
        stack.push(x);
        while (!helper.empty()) {
            stack.push(helper.top());
            helper.pop();
        }
    }

    int pop() {
        const int top = stack.top();
        stack.pop();
        return top;
    }

    int peek() { return stack.top(); }

    bool empty() { return stack.empty(); }
};
