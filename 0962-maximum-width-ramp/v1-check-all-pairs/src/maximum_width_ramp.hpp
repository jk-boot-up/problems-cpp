#pragma once

#include <iterator>
#include <vector>

class MaximumWidthRamp {
public:
    int maxWidthRamp(const std::vector<int>& nums) {
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = std::ssize(nums) - 1; j - i > best; --j)
                if (nums[i] <= nums[j]) best = j - i;
        return best;
    }
};
