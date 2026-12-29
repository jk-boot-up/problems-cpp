#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestNiceSubarray {
public:
    int longestNiceSubarray(const std::vector<int>& nums) {
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int used = 0, j = i;
            while (j < std::ssize(nums) && (used & nums[j]) == 0) used |= nums[j++];
            best = std::max(best, j - i);
        }
        return best;
    }
};
