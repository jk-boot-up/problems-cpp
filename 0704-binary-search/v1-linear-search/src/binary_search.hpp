#pragma once

#include <iterator>
#include <vector>

class BinarySearch {
public:
    int search(const std::vector<int>& nums, int target) {
        for (int i = 0; i < std::ssize(nums) && nums[i] <= target; ++i)
            if (nums[i] == target) return i;
        return -1;
    }
};
