#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class LargestSumSubsequence {
public:
    std::vector<int> maxSubsequence(const std::vector<int>& nums, int k) {
        auto larger = [&](int a, int b) { return nums[a] > nums[b]; };
        std::priority_queue<int, std::vector<int>, decltype(larger)> heap(larger);  // index of the smallest on top
        for (int i = 0; i < std::ssize(nums); ++i) {
            heap.push(i);
            if (std::ssize(heap) > k) heap.pop();
        }
        std::vector<int> kept;
        for (; !heap.empty(); heap.pop()) kept.push_back(heap.top());
        std::sort(kept.begin(), kept.end());  // back to the original order
        std::vector<int> out;
        for (int i : kept) out.push_back(nums[i]);
        return out;
    }
};
