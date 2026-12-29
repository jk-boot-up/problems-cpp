#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestContinuousIncreasing {
public:
    int findLengthOfLCIS(const std::vector<int>& nums) {
        int best = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            int end = start + 1;
            while (end < std::ssize(nums) && nums[end] > nums[end - 1]) ++end;
            best = std::max(best, end - start);
        }
        return best;
    }
};
