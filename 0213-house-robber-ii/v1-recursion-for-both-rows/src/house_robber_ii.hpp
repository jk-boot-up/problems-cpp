#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class HouseRobberII {
public:
    int rob(const std::vector<int>& nums) {
        if (std::ssize(nums) == 1) return nums[0];
        return std::max(best(nums, 0, static_cast<int>(nums.size()) - 1), best(nums, 1, static_cast<int>(nums.size())));
    }

private:
    int best(const std::vector<int>& nums, int from, int end) {
        if (from >= end) return 0;
        return std::max(nums[from] + best(nums, from + 2, end), best(nums, from + 1, end));
    }
};
