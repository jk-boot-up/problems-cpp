#pragma once

#include <functional>
#include <iterator>
#include <queue>
#include <vector>

class KthLargestInStream {
    int k = 0;
    std::priority_queue<int, std::vector<int>, std::greater<>> heap;

public:
    KthLargestInStream(int k, const std::vector<int>& nums) : k(k) {
        for (int x : nums) add(x);
    }

    int add(int val) {
        heap.push(val);
        if (std::ssize(heap) > k) heap.pop();
        return heap.top();
    }
};
