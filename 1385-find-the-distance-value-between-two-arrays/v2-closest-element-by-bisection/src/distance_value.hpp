#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class DistanceValue {
public:
    int findTheDistanceValue(const std::vector<int>& arr1, const std::vector<int>& arr2, int d) {
        std::vector<int> sorted = arr2;
        std::sort(sorted.begin(), sorted.end());
        int count = 0;
        for (int x : arr1) {
            int lo = 0, hi = std::ssize(sorted);
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (sorted[mid] >= x - d) hi = mid;
                else lo = mid + 1;
            }
            if (lo == std::ssize(sorted) || sorted[lo] > x + d) ++count;
        }
        return count;
    }
};
