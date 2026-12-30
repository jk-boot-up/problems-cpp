#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class ShortestSubarrayToRemove {
public:
    int findLengthOfShortestSubarray(const std::vector<int>& arr) {
        int n = std::ssize(arr), start = n - 1;
        while (start > 0 && arr[start - 1] <= arr[start]) --start;
        int best = start;
        for (int left = 0; left < start && (left == 0 || arr[left - 1] <= arr[left]); ++left) {
            int lo = start, hi = n;
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (arr[mid] >= arr[left]) hi = mid;
                else lo = mid + 1;
            }
            best = std::min(best, lo - left - 1);
        }
        return best;
    }
};
