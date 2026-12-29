#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestNiceSubarray {
public:
    int longestNiceSubarray(const std::vector<int>& nums) {
        int used = 0, from = 0, best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            while ((used & nums[i]) != 0) used ^= nums[from++];
            used |= nums[i];
            best = std::max(best, i - from + 1);
        }
        return best;
    }
};
