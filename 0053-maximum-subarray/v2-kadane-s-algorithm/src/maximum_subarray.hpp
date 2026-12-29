#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumSubarray {
public:
    int maxSubArray(const std::vector<int>& nums) {
        int cur = nums[0], best = nums[0];
        for (int i = 1; i < std::ssize(nums); ++i) {
            cur = std::max(nums[i], cur + nums[i]);
            best = std::max(best, cur);
        }
        return best;
    }
};
