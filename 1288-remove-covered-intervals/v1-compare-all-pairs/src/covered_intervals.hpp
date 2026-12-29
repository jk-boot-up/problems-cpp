#pragma once

#include <vector>

class CoveredIntervals {
public:
    int removeCoveredIntervals(const std::vector<std::vector<int>>& intervals) {
        int left = 0;
        for (const std::vector<int>& a : intervals) {
            bool covered = false;
            for (const std::vector<int>& b : intervals) covered |= a != b && b[0] <= a[0] && a[1] <= b[1];
            if (!covered) ++left;
        }
        return left;
    }
};
