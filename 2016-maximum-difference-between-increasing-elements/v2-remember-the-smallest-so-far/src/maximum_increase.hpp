#pragma once

#include <algorithm>
#include <vector>

class MaximumIncrease {
public:
    int maximumDifference(const std::vector<int>& nums) {
        int min = nums[0], best = -1;
        for (int x : nums) {
            if (x > min) best = std::max(best, x - min);
            else min = x;
        }
        return best;
    }
};
