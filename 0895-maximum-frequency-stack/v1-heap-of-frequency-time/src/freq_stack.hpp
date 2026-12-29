#pragma once

#include <queue>
#include <vector>

#include "my_hash_map.hpp"

class FreqStack {
    MyHashMap<int, int> count;
    struct HeapOrder {
        bool operator()(const std::vector<int>& a, const std::vector<int>& b) const {
            return a[0] != b[0] ? b[0] > a[0] : b[1] > a[1];
        }
    };
    std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, HeapOrder> heap;
    int time = 0;

public:
    FreqStack() {}

    void push(int val) { heap.push({++count[val], time++, val}); }

    int pop() {
        int val = heap.top()[2];
        heap.pop();
        --count[val];
        return val;
    }
};
