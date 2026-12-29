#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaxProductOfTwo {
public:
    int maxProduct(const std::vector<int>& nums) {
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums); ++j) best = std::max(best, (nums[i] - 1) * (nums[j] - 1));
        return best;
    }
};
