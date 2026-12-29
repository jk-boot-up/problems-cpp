#pragma once

#include <algorithm>
#include <vector>

class GcdOfArray {
public:
    int findGCD(const std::vector<int>& nums) {
        int min = nums[0], max = nums[0];
        for (int x : nums) {
            min = std::min(min, x);
            max = std::max(max, x);
        }
        while (min > 0) {
            int rest = max % min;
            max = min;
            min = rest;
        }
        return max;
    }
};
