#pragma once

#include <iterator>
#include <vector>

class SubsetXorTotals {
public:
    int subsetXORSum(const std::vector<int>& nums) { return sum(nums, 0, 0); }

private:
    int sum(const std::vector<int>& nums, int i, int xor_) {
        if (i == std::ssize(nums)) return xor_;
        return sum(nums, i + 1, xor_) + sum(nums, i + 1, xor_ ^ nums[i]);
    }
};
