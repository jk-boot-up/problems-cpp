#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class NumSubseqSumCondition {
public:
    int numSubseq(std::vector<int>& nums, int target) {
        std::sort(nums.begin(), nums.end());
        long long total = 0;
        for (int i = 0; i < std::ssize(nums) && 2 * nums[i] <= target; ++i) {
            long long ways = 1;
            for (int j = i + 1; j < std::ssize(nums) && nums[i] + nums[j] <= target; ++j)
                ways = 2 * ways % 1'000'000'007;
            total += ways;
        }
        return static_cast<int>(total % 1'000'000'007);
    }
};
