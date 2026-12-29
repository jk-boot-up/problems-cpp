#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ValidTriangleNumber {
public:
    int triangleNumber(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int total = 0;
        for (int c = std::ssize(nums) - 1; c >= 2; --c) {
            for (int lo = 0, hi = c - 1; lo < hi;) {
                if (nums[lo] + nums[hi] > nums[c]) total += hi-- - lo;
                else ++lo;
            }
        }
        return total;
    }
};
