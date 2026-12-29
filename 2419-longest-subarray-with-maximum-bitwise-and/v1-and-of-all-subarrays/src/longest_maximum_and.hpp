#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestMaximumAnd {
public:
    int longestSubarray(const std::vector<int>& nums) {
        int max = 0, best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int and_ = nums[i];
            for (int j = i; j < std::ssize(nums); ++j) {
                and_ &= nums[j];
                if (and_ > max) {
                    max = and_;
                    best = 0;
                }
                if (and_ == max) best = std::max(best, j - i + 1);
            }
        }
        return best;
    }
};
