#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class ShortestUnsortedSubarray {
public:
    int findUnsortedSubarray(const std::vector<int>& nums) {
        int n = std::ssize(nums), end = -1, start = 0;
        int max = INT_MIN, min = INT_MAX;
        for (int i = 0; i < n; ++i) {
            max = std::max(max, nums[i]);
            if (nums[i] < max) end = i;
        }
        for (int i = n - 1; i >= 0; --i) {
            min = std::min(min, nums[i]);
            if (nums[i] > min) start = i;
        }
        return end == -1 ? 0 : end - start + 1;
    }
};
