#pragma once

#include <iterator>
#include <vector>

class MaximumOrSubsets {
public:
    int countMaxOrSubsets(const std::vector<int>& nums) {
        int max = 0;
        for (int x : nums) max |= x;
        return count(nums, 0, 0, max);
    }

private:
    int count(const std::vector<int>& nums, int i, int or_, int max) {
        if (or_ == max) return 1 << (static_cast<int>(nums.size()) - i);
        if (i == std::ssize(nums)) return 0;
        return count(nums, i + 1, or_, max) + count(nums, i + 1, or_ | nums[i], max);
    }
};
