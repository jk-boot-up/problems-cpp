#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestSubarrayWithinLimit {
public:
    int longestSubarray(const std::vector<int>& nums, int limit) {
        int best = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            int low = nums[start], high = nums[start], end = start;
            while (end < std::ssize(nums)) {
                low = std::min(low, nums[end]);
                high = std::max(high, nums[end]);
                if (high - low > limit) break;
                ++end;
            }
            best = std::max(best, end - start);
        }
        return best;
    }
};
