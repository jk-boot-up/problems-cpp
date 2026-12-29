#pragma once

#include <algorithm>
#include <vector>

class MaximumOr {
public:
    long long maximumOr(const std::vector<int>& nums, int k) {
        long long all = 0, twice = 0, best = 0;
        for (int x : nums) {
            twice |= all & x;
            all |= x;
        }
        for (long long x : nums) best = std::max(best, twice | (all ^ x) | (x << k));
        return best;
    }
};
