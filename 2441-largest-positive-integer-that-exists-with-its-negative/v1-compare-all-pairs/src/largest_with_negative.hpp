#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

class LargestWithNegative {
public:
    int findMaxK(const std::vector<int>& nums) {
        int best = -1;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = 0; j < i; ++j)
                if (nums[i] + nums[j] == 0) best = std::max(best, std::abs(nums[i]));
        return best;
    }
};
