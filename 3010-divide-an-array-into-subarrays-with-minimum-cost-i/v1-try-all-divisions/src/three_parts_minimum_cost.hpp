#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class ThreePartsMinimumCost {
public:
    int minimumCost(const std::vector<int>& nums) {
        int best = INT_MAX;
        for (int i = 1; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums); ++j) best = std::min(best, nums[0] + nums[i] + nums[j]);
        return best;
    }
};
