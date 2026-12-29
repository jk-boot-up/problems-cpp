#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class CountFairPairs {
public:
    long long countFairPairs(std::vector<int> nums, int lower, int upper) {
        std::sort(nums.begin(), nums.end());
        return countUpTo(nums, upper) - countUpTo(nums, lower - 1LL);
    }

private:
    long long countUpTo(const std::vector<int>& nums, long long limit) {
        long long pairs = 0;
        for (int l = 0, r = std::ssize(nums) - 1; l < r;) {
            if (static_cast<long long>(nums[l]) + nums[r] <= limit) pairs += r - l++;
            else --r;
        }
        return pairs;
    }
};
