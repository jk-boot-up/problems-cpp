#pragma once

#include <deque>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class FreqStack {
    MyHashMap<int, int> count;
    std::vector<std::deque<int>> layers;

public:
    FreqStack() {}

    void push(int val) {
        int f = ++count[val];
        if (f > std::ssize(layers)) layers.emplace_back();
        layers[f - 1].push_front(val);
    }

    int pop() {
        const int front = layers.back().front();
        layers.back().pop_front();
        int val = front;
        if (layers.back().empty()) layers.pop_back();
        --count[val];
        return val;
    }
};
