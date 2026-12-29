#pragma once

#include <iterator>
#include <vector>

class MonotonicArray {
public:
    bool isMonotonic(const std::vector<int>& nums) {
        int direction = (nums.back() > nums[0]) - (nums.back() < nums[0]);
        for (int i = 1; i < std::ssize(nums); ++i) {
            int step = (nums[i] > nums[i - 1]) - (nums[i] < nums[i - 1]);
            if (step != 0 && step != direction) return false;
        }
        return true;
    }
};
