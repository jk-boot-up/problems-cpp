#pragma once

#include <iterator>
#include <vector>

class MonotonicArray {
public:
    bool isMonotonic(const std::vector<int>& nums) {
        bool rises = false, falls = false;
        for (int i = 1; i < std::ssize(nums); ++i) {
            rises |= nums[i] > nums[i - 1];
            falls |= nums[i] < nums[i - 1];
        }
        return !(rises && falls);
    }
};
