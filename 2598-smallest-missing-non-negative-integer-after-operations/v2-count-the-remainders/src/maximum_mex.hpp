#pragma once

#include <vector>

class MaximumMex {
public:
    int findSmallestInteger(const std::vector<int>& nums, int value) {
        std::vector<int> supply(value);
        for (int x : nums) ++supply[(x % value + value) % value];
        int mex = 0;
        while (supply[mex % value]-- > 0) ++mex;
        return mex;
    }
};
