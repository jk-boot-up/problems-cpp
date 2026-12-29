#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumCircularSubarray {
public:
    int maxSubarraySumCircular(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = nums[0];
        for (int start = 0; start < n; ++start) {
            int sum = 0;
            for (int length = 0; length < n; ++length) {
                sum += nums[(start + length) % n];
                best = std::max(best, sum);
            }
        }
        return best;
    }
};
