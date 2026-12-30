#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class SearchRotatedArray {
public:
    int search(const std::vector<int>& nums, int target) {
        int n = std::ssize(nums), lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else hi = mid;
        }
        int start = lo;
        lo = 0;
        hi = n - 1;
        while (lo <= hi) {
            int mid = std::midpoint(lo, hi), index = (start + mid) % n;
            if (nums[index] == target) return index;
            if (nums[index] < target) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }
};
