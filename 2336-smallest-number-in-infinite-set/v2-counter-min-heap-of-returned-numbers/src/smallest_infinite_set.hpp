#pragma once

#include <functional>
#include <queue>
#include <vector>

#include "my_hash_set.hpp"

class SmallestInfiniteSet {
    int next = 1;
    std::priority_queue<int, std::vector<int>, std::greater<>> returned;
    MyHashSet<int> inHeap;

public:
    int popSmallest() {
        if (!returned.empty()) {
            int x = returned.top();
            returned.pop();
            inHeap.erase(x);
            return x;
        }
        return next++;
    }

    void addBack(int num) {
        if (num < next && inHeap.insert(num)) returned.push(num);
    }
};
