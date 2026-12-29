#pragma once

#include <iterator>
#include <vector>

class WaysToSplit {
public:
    int waysToSplitArray(const std::vector<int>& nums) {
        long long left = 0, right = 0;
        for (int x : nums) right += x;
        int ways = 0;
        for (int i = 0; i < std::ssize(nums) - 1; ++i) {
            left += nums[i];
            right -= nums[i];
            if (left >= right) ++ways;
        }
        return ways;
    }
};
