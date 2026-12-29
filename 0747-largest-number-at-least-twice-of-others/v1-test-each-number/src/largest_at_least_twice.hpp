#pragma once

#include <iterator>
#include <vector>

class LargestAtLeastTwice {
public:
    int dominantIndex(const std::vector<int>& nums) {
        for (int i = 0; i < std::ssize(nums); ++i) {
            int j = 0;
            while (j < std::ssize(nums) && (j == i || nums[i] >= 2 * nums[j])) ++j;
            if (j == std::ssize(nums)) return i;
        }
        return -1;
    }
};
