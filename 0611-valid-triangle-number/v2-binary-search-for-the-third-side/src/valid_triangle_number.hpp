#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class ValidTriangleNumber {
public:
    int triangleNumber(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int total = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = i + 1; j < std::ssize(nums); ++j) {
                int lo = j + 1, hi = std::ssize(nums);
                while (lo < hi) {
                    int mid = std::midpoint(lo, hi);
                    if (nums[mid] < nums[i] + nums[j]) lo = mid + 1;
                    else hi = mid;
                }
                total += lo - j - 1;
            }
        }
        return total;
    }
};
