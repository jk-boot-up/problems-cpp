#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumIncrease {
public:
    int maximumDifference(const std::vector<int>& nums) {
        int best = -1;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums); ++j)
                if (nums[j] > nums[i]) best = std::max(best, nums[j] - nums[i]);
        return best;
    }
};
