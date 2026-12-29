#pragma once

#include <algorithm>
#include <vector>

class MinStack {
    std::vector<int> values;

public:
    void push(int val) { values.push_back(val); }

    void pop() { values.pop_back(); }

    int top() { return values.back(); }

    int getMin() {
        int min = values.front();
        for (int v : values) min = std::min(min, v);
        return min;
    }
};
