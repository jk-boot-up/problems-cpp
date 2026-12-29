#pragma once

#include <algorithm>
#include <vector>

class PositiveNegativeCount {
public:
    int maximumCount(const std::vector<int>& nums) {
        int positive = 0, negative = 0;
        for (int x : nums) {
            if (x > 0) ++positive;
            if (x < 0) ++negative;
        }
        return std::max(positive, negative);
    }
};
