#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SlidingWindowMaximum {
public:
    std::vector<int> maxSlidingWindow(const std::vector<int>& nums, int k) {
        std::vector<int> out(std::ssize(nums) - k + 1);
        for (int start = 0; start < std::ssize(out); ++start) {
            out[start] = nums[start];
            for (int i = start + 1; i < start + k; ++i) out[start] = std::max(out[start], nums[i]);
        }
        return out;
    }
};
