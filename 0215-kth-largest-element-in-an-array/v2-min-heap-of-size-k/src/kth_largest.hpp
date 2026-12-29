#pragma once

#include <functional>
#include <iterator>
#include <queue>
#include <vector>

class KthLargest {
public:
    int findKthLargest(const std::vector<int>& nums, int k) {
        std::priority_queue<int, std::vector<int>, std::greater<>> heap;
        for (int x : nums) {
            heap.push(x);
            if (std::ssize(heap) > k) heap.pop();
        }
        return heap.top();
    }
};
