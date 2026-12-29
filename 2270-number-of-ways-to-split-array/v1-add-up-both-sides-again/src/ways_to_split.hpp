#pragma once

#include <iterator>
#include <vector>

class WaysToSplit {
public:
    int waysToSplitArray(const std::vector<int>& nums) {
        int ways = 0;
        for (int i = 0; i < std::ssize(nums) - 1; ++i) {
            long long difference = 0;
            for (int j = 0; j < std::ssize(nums); ++j) difference += j <= i ? nums[j] : -nums[j];
            if (difference >= 0) ++ways;
        }
        return ways;
    }
};
