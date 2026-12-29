#pragma once

#include <iterator>
#include <vector>

class FindMinimumRotatedII {
public:
    int findMin(const std::vector<int>& nums) {
        int lo = 0, hi = std::ssize(nums) - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else if (nums[mid] < nums[hi]) hi = mid;
            else --hi;
        }
        return nums[lo];
    }
};
