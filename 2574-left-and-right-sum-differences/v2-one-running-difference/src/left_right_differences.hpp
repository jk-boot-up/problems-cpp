#pragma once

#include <cstdlib>
#include <iterator>
#include <vector>

class LeftRightDifferences {
public:
    std::vector<int> leftRightDifference(const std::vector<int>& nums) {
        int left = 0, right = 0;
        for (int x : nums) right += x;
        std::vector<int> out(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) {
            right -= nums[i];
            out[i] = std::abs(left - right);
            left += nums[i];
        }
        return out;
    }
};
