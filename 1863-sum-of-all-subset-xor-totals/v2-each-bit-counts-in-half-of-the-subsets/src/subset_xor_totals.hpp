#pragma once

#include <vector>

class SubsetXorTotals {
public:
    int subsetXORSum(const std::vector<int>& nums) {
        int bits = 0;
        for (int x : nums) bits |= x;
        return bits << (static_cast<int>(nums.size()) - 1);
    }
};
