#pragma once

#include <algorithm>
#include <vector>

class PredictTheWinner {
public:
    bool predictTheWinner(const std::vector<int>& nums) {
        return lead(nums, 0, static_cast<int>(nums.size()) - 1) >= 0;
    }

private:
    int lead(const std::vector<int>& nums, int i, int j) {
        if (i == j) return nums[i];
        return std::max(nums[i] - lead(nums, i + 1, j), nums[j] - lead(nums, i, j - 1));
    }
};
