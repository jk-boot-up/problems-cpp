#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestMonotonicSubarray {
public:
    int longestMonotonicSubarray(const std::vector<int>& nums) {
        int up = 1, down = 1, best = 1;
        for (int i = 1; i < std::ssize(nums); ++i) {
            up = nums[i] > nums[i - 1] ? up + 1 : 1;
            down = nums[i] < nums[i - 1] ? down + 1 : 1;
            best = std::max(best, std::max(up, down));
        }
        return best;
    }
};
