#pragma once

#include <iterator>
#include <vector>

class TargetSum {
public:
    int findTargetSumWays(const std::vector<int>& nums, int target) { return count(nums, 0, target); }

private:
    int count(const std::vector<int>& nums, int i, int left) {
        if (i == std::ssize(nums)) return left == 0 ? 1 : 0;
        return count(nums, i + 1, left - nums[i]) + count(nums, i + 1, left + nums[i]);
    }
};
