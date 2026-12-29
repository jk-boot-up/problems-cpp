#pragma once

#include <iterator>
#include <vector>

class WaysToMakeFair {
public:
    int waysToMakeFair(const std::vector<int>& nums) {
        std::vector<int> left(2);
        std::vector<int> right(2);
        for (int i = 0; i < std::ssize(nums); ++i) right[i % 2] += nums[i];
        int ways = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            right[i % 2] -= nums[i];
            if (left[0] + right[1] == left[1] + right[0]) ++ways;
            left[i % 2] += nums[i];
        }
        return ways;
    }
};
