#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class KthMissingPositive {
public:
    int findKthPositive(const std::vector<int>& arr, int k) {
        int lo = 0, hi = std::ssize(arr);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (arr[mid] - mid - 1 < k) lo = mid + 1;
            else hi = mid;
        }
        return lo + k;
    }
};
