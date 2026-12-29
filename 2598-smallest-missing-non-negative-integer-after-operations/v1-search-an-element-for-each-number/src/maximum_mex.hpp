#pragma once

#include <iterator>
#include <vector>

class MaximumMex {
public:
    int findSmallestInteger(const std::vector<int>& nums, int value) {
        std::vector<bool> used(nums.size());
        for (int mex = 0;; ++mex) {
            int i = 0;
            while (i < std::ssize(nums) && (used[i] || (((nums[i] - mex) % value + value) % value) != 0)) ++i;
            if (i == std::ssize(nums)) return mex;
            used[i] = true;
        }
    }
};
