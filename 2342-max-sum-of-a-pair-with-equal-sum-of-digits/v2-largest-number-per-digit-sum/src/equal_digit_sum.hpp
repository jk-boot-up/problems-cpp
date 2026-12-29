#pragma once

#include <algorithm>
#include <vector>

class EqualDigitSum {
public:
    int maximumSum(const std::vector<int>& nums) {
        std::vector<int> largest(82);
        int best = -1;
        for (int x : nums) {
            int sum = 0;
            for (int rest = x; rest > 0; rest /= 10) sum += rest % 10;
            if (largest[sum] > 0) best = std::max(best, largest[sum] + x);
            largest[sum] = std::max(largest[sum], x);
        }
        return best;
    }
};
