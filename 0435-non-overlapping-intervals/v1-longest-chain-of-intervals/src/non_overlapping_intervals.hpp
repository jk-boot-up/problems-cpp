#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class NonOverlappingIntervals {
public:
    int eraseOverlapIntervals(const std::vector<std::vector<int>>& intervals) {
        std::vector<std::vector<int>> sorted = intervals;
        std::stable_sort(sorted.begin(), sorted.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        int n = std::ssize(sorted), best = 0;
        std::vector<int> keep(n);
        for (int i = 0; i < n; ++i) {
            keep[i] = 1;
            for (int j = 0; j < i; ++j)
                if (sorted[j][1] <= sorted[i][0]) keep[i] = std::max(keep[i], keep[j] + 1);
            best = std::max(best, keep[i]);
        }
        return n - best;
    }
};
