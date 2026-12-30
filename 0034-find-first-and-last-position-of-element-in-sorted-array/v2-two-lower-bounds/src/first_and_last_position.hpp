#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class FirstAndLastPosition {
public:
    std::vector<int> searchRange(const std::vector<int>& nums, int target) {
        int first = lower(nums, target);
        if (first == std::ssize(nums) || nums[first] != target) return {-1, -1};
        return {first, lower(nums, static_cast<long long>(target) + 1) - 1};
    }

private:
    static int lower(const std::vector<int>& nums, long long x) {
        int lo = 0, hi = std::ssize(nums);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] < x) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
