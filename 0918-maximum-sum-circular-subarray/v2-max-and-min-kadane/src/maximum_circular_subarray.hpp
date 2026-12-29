#pragma once

#include <algorithm>
#include <vector>

class MaximumCircularSubarray {
public:
    int maxSubarraySumCircular(const std::vector<int>& nums) {
        int total = 0, curMax = 0, curMin = 0, best = nums[0], worst = nums[0];
        for (int x : nums) {
            curMax = std::max(x, curMax + x);
            best = std::max(best, curMax);
            curMin = std::min(x, curMin + x);
            worst = std::min(worst, curMin);
            total += x;
        }
        return best < 0 ? best : std::max(best, total - worst);
    }
};
