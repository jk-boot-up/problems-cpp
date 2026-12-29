#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class PartitionEqualSubsetSum {
public:
    bool canPartition(const std::vector<int>& nums) {
        int total = std::accumulate(nums.begin(), nums.end(), 0);
        return total % 2 == 0 && reach(nums, 0, total / 2);
    }

private:
    bool reach(const std::vector<int>& nums, int i, int left) {
        if (left == 0) return true;
        if (left < 0 || i == std::ssize(nums)) return false;
        return reach(nums, i + 1, left - nums[i]) || reach(nums, i + 1, left);
    }
};
