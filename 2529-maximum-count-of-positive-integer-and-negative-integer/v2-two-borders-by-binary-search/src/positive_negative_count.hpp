#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class PositiveNegativeCount {
public:
    int maximumCount(const std::vector<int>& nums) {
        return std::max(firstAtLeast(nums, 0), static_cast<int>(nums.size()) - firstAtLeast(nums, 1));
    }

private:
    int firstAtLeast(const std::vector<int>& nums, int target) {
        int lo = 0, hi = std::ssize(nums);
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (nums[mid] >= target) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
