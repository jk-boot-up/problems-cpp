#pragma once

#include <cstdlib>
#include <vector>

class ClosestToZero {
public:
    int findClosestNumber(const std::vector<int>& nums) {
        int best = nums[0];
        for (int x : nums) {
            int a = std::abs(x), b = std::abs(best);
            if (a < b || (a == b && x > best)) best = x;
        }
        return best;
    }
};
