#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MinimizeMaxPairSum {
public:
    int minPairSum(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int worst = 0;
        for (int i = 0, j = std::ssize(nums) - 1; i < j; ++i, --j) worst = std::max(worst, nums[i] + nums[j]);
        return worst;
    }
};
