#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class SearchInsertPosition {
public:
    int searchInsert(const std::vector<int>& nums, int target) {
        int lo = 0, hi = std::ssize(nums);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] < target) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
