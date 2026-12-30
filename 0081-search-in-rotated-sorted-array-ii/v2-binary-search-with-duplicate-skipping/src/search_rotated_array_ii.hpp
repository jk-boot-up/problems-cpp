#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class SearchRotatedArrayII {
public:
    bool search(const std::vector<int>& nums, int target) {
        int lo = 0, hi = std::ssize(nums) - 1;
        while (lo <= hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] == target) return true;
            if (nums[lo] == nums[mid] && nums[mid] == nums[hi]) {
                ++lo;
                --hi;
            } else if (nums[lo] <= nums[mid]) {
                if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
                else lo = mid + 1;
            } else {
                if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return false;
    }
};
