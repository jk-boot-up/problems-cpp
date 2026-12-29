#pragma once

#include <iterator>
#include <queue>
#include <vector>

class SlidingWindowMaximum {
public:
    std::vector<int> maxSlidingWindow(const std::vector<int>& nums, int k) {
        std::vector<int> out(std::ssize(nums) - k + 1);
        auto heapOrder = [&](int a, int b) { return nums[b] > nums[a]; };
        std::priority_queue<int, std::vector<int>, decltype(heapOrder)> heap(heapOrder);
        for (int i = 0; i < std::ssize(nums); ++i) {
            heap.push(i);
            while (heap.top() <= i - k) heap.pop();
            if (i >= k - 1) out[i - k + 1] = nums[heap.top()];
        }
        return out;
    }
};
