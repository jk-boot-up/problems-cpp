#pragma once

#include <iterator>
#include <vector>

class FindPivotIndex {
public:
    int pivotIndex(const std::vector<int>& nums) {
        int total = 0, left = 0;
        for (int x : nums) total += x;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (left == total - left - nums[i]) return i;
            left += nums[i];
        }
        return -1;
    }
};
