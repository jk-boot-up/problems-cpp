#pragma once

#include <algorithm>
#include <vector>

class MaximumAscendingSum {
public:
    int maxAscendingSum(const std::vector<int>& nums) {
        int sum = 0, best = 0, last = 0;
        for (int x : nums) {
            sum = x > last ? sum + x : x;
            best = std::max(best, sum);
            last = x;
        }
        return best;
    }
};
