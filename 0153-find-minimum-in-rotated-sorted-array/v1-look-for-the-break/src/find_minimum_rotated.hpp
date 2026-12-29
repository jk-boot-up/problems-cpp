#pragma once

#include <iterator>
#include <vector>

class FindMinimumRotated {
public:
    int findMin(const std::vector<int>& nums) {
        for (int i = 1; i < std::ssize(nums); ++i)
            if (nums[i] < nums[i - 1]) return nums[i];
        return nums[0];
    }
};
