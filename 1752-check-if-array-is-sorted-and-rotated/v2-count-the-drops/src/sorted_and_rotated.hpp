#pragma once

#include <iterator>
#include <vector>

class SortedAndRotated {
public:
    bool check(const std::vector<int>& nums) {
        int drops = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            if (nums[i] > nums[(i + 1) % std::ssize(nums)]) ++drops;
        return drops <= 1;
    }
};
