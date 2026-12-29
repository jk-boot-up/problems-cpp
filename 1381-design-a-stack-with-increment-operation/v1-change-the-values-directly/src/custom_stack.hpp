#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class CustomStack {
    std::vector<int> values;
    int size = 0;

public:
    explicit CustomStack(int maxSize) { values = std::vector<int>(maxSize); }

    void push(int x) {
        if (size < std::ssize(values)) values[size++] = x;
    }

    int pop() { return size == 0 ? -1 : values[--size]; }

    void increment(int k, int val) {
        for (int i = 0; i < std::min(k, size); ++i) values[i] += val;
    }
};
