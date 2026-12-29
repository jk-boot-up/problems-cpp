#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>
#include <iterator>
#include <vector>

class GoodSubarraySum {
public:
    long long maximumSubarraySum(const std::vector<int>& nums, int k) {
        long long best = LLONG_MIN;
        for (int i = 0; i < std::ssize(nums); ++i) {
            long long sum = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                sum += nums[j];
                if (std::abs(static_cast<long long>(nums[i]) - nums[j]) == k) best = std::max(best, sum);
            }
        }
        return best == LLONG_MIN ? 0 : best;
    }
};
