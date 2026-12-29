#pragma once

#include <algorithm>
#include <vector>

class CoveredIntervals {
public:
    int removeCoveredIntervals(const std::vector<std::vector<int>>& intervals) {
        std::vector<std::vector<int>> sorted = intervals;
        std::stable_sort(sorted.begin(), sorted.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] < b[0] : b[1] < a[1];
        });
        int left = 0, end = 0;
        for (const std::vector<int>& interval : sorted) {
            if (interval[1] <= end) continue;
            end = interval[1];
            ++left;
        }
        return left;
    }
};
