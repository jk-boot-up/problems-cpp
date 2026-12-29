#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class NonOverlappingIntervals {
public:
    int eraseOverlapIntervals(const std::vector<std::vector<int>>& intervals) {
        std::vector<std::vector<int>> a = intervals;
        std::stable_sort(a.begin(), a.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        int removed = 0, end = INT_MIN;
        for (const std::vector<int>& iv : a) {
            if (iv[0] >= end) end = iv[1];
            else ++removed;
        }
        return removed;
    }
};
