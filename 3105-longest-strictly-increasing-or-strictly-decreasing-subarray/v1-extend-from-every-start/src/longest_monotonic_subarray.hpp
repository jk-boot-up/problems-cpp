#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestMonotonicSubarray {
public:
    int longestMonotonicSubarray(const std::vector<int>& nums) {
        int best = 1;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int up = i + 1, down = i + 1;
            while (up < std::ssize(nums) && nums[up] > nums[up - 1]) ++up;
            while (down < std::ssize(nums) && nums[down] < nums[down - 1]) ++down;
            best = std::max(best, std::max(up, down) - i);
        }
        return best;
    }
};
