#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class FindMinimumRotated {
public:
    int findMin(const std::vector<int>& nums) {
        int lo = 0, hi = std::ssize(nums) - 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else hi = mid;
        }
        return nums[lo];
    }
};
