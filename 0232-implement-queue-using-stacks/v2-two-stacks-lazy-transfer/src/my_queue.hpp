#pragma once

#include <stack>

class MyQueue {
    std::stack<int> in;
    std::stack<int> out;

public:
    void push(int x) { in.push(x); }

    int pop() {
        peek();
        const int top = out.top();
        out.pop();
        return top;
    }

    int peek() {
        if (out.empty()) {
            while (!in.empty()) {
                out.push(in.top());
                in.pop();
            }
        }
        return out.top();
    }

    bool empty() { return in.empty() && out.empty(); }
};
