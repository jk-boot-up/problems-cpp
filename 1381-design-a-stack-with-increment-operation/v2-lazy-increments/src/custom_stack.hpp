#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class CustomStack {
    std::vector<int> stack;
    std::vector<int> inc;
    int size = 0;

public:
    explicit CustomStack(int maxSize) {
        stack = std::vector<int>(maxSize);
        inc = std::vector<int>(maxSize);
    }

    void push(int x) {
        if (size < std::ssize(stack)) stack[size++] = x;
    }

    int pop() {
        if (size == 0) return -1;
        int i = --size, v = stack[i] + inc[i];
        if (i > 0) inc[i - 1] += inc[i];
        inc[i] = 0;
        return v;
    }

    void increment(int k, int val) {
        int top = std::min(k, size) - 1;
        if (top >= 0) inc[top] += val;
    }
};
