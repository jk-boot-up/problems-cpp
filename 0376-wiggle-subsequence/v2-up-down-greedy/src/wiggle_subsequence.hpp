#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class WiggleSubsequence {
public:
    int wiggleMaxLength(const std::vector<int>& nums) {
        int up = 1, down = 1;
        for (int i = 1; i < std::ssize(nums); ++i) {
            if (nums[i] > nums[i - 1]) up = down + 1;
            else if (nums[i] < nums[i - 1]) down = up + 1;
        }
        return std::max(up, down);
    }
};
