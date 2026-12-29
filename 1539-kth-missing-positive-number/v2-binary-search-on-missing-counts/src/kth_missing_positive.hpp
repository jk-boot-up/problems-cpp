#pragma once

#include <iterator>
#include <vector>

class KthMissingPositive {
public:
    int findKthPositive(const std::vector<int>& arr, int k) {
        int lo = 0, hi = std::ssize(arr);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (arr[mid] - mid - 1 < k) lo = mid + 1;
            else hi = mid;
        }
        return lo + k;
    }
};
