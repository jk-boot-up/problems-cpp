#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaxProductOfTwo {
public:
    int maxProduct(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        return (nums.back() - 1) * (nums[std::ssize(nums) - 2] - 1);
    }
};
