#pragma once

#include <algorithm>
#include <vector>

class GcdOfArray {
public:
    int findGCD(const std::vector<int>& nums) {
        int min = *std::min_element(nums.begin(), nums.end());
        int max = *std::max_element(nums.begin(), nums.end());
        int divisor = min;
        while (min % divisor != 0 || max % divisor != 0) --divisor;
        return divisor;
    }
};
