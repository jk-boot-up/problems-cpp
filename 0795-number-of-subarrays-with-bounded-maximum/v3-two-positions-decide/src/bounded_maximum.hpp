#pragma once

#include <iterator>
#include <vector>

class BoundedMaximum {
public:
    int numSubarrayBoundedMax(const std::vector<int>& nums, int left, int right) {
        int total = 0, tooLarge = -1, enough = -1;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (nums[i] > right) tooLarge = i;
            if (nums[i] >= left) enough = i;
            total += enough - tooLarge;
        }
        return total;
    }
};
