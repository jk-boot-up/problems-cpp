#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class BinarySearch {
public:
    int search(const std::vector<int>& nums, int target) {
        int lo = 0, hi = std::ssize(nums) - 1;
        while (lo <= hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] == target) return mid;
            if (nums[mid] < target) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }
};
