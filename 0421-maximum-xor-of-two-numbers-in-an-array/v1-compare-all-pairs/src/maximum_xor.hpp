#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumXor {
public:
    int findMaximumXOR(const std::vector<int>& nums) {
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = 0; j < i; ++j) best = std::max(best, nums[i] ^ nums[j]);
        return best;
    }
};
