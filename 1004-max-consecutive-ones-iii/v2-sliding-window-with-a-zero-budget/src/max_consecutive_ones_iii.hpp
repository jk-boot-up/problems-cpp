#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaxConsecutiveOnesIII {
public:
    int longestOnes(const std::vector<int>& nums, int k) {
        int left = 0, zeros = 0, best = 0;
        for (int right = 0; right < std::ssize(nums); ++right) {
            if (nums[right] == 0) ++zeros;
            while (zeros > k) {
                if (nums[left++] == 0) --zeros;
            }
            best = std::max(best, right - left + 1);
        }
        return best;
    }
};
