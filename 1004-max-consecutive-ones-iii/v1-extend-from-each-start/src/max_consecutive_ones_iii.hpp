#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaxConsecutiveOnesIII {
public:
    int longestOnes(const std::vector<int>& nums, int k) {
        int best = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            int zeros = 0, end = start;
            while (end < std::ssize(nums) && zeros + 1 - nums[end] <= k) zeros += 1 - nums[end++];
            best = std::max(best, end - start);
        }
        return best;
    }
};
