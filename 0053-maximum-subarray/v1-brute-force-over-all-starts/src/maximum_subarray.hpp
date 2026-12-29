#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MaximumSubarray {
public:
    int maxSubArray(const std::vector<int>& nums) {
        int best = INT_MIN;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int sum = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                sum += nums[j];
                best = std::max(best, sum);
            }
        }
        return best;
    }
};
