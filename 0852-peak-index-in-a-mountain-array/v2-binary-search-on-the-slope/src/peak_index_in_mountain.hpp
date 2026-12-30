#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class PeakIndexInMountain {
public:
    int peakIndexInMountainArray(const std::vector<int>& arr) {
        int lo = 0, hi = std::ssize(arr) - 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (arr[mid] < arr[mid + 1]) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
