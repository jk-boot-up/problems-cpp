#pragma once

#include <iterator>
#include <vector>

class RunningSum {
public:
    std::vector<int> runningSum(const std::vector<int>& nums) {
        std::vector<int> sums(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = 0; j <= i; ++j) sums[i] += nums[j];
        return sums;
    }
};
