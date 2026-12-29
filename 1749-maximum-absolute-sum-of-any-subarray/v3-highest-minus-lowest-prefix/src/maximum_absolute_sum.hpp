#pragma once

#include <algorithm>
#include <vector>

class MaximumAbsoluteSum {
public:
    int maxAbsoluteSum(const std::vector<int>& nums) {
        int prefix = 0, min = 0, max = 0;
        for (int x : nums) {
            prefix += x;
            min = std::min(min, prefix);
            max = std::max(max, prefix);
        }
        return max - min;
    }
};
