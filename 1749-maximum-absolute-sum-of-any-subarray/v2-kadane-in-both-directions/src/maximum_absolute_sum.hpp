#pragma once

#include <algorithm>
#include <vector>

class MaximumAbsoluteSum {
public:
    int maxAbsoluteSum(const std::vector<int>& nums) {
        int high = 0, low = 0, best = 0;
        for (int x : nums) {
            high = std::max(0, high + x);
            low = std::min(0, low + x);
            best = std::max(best, std::max(high, -low));
        }
        return best;
    }
};
