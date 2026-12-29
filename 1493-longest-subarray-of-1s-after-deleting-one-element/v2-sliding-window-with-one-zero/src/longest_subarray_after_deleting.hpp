#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestSubarrayAfterDeleting {
public:
    int longestSubarray(const std::vector<int>& nums) {
        int left = 0, zeros = 0, best = 0;
        for (int right = 0; right < std::ssize(nums); ++right) {
            if (nums[right] == 0) ++zeros;
            while (zeros > 1) {
                if (nums[left++] == 0) --zeros;
            }
            best = std::max(best, right - left);
        }
        return best;
    }
};
