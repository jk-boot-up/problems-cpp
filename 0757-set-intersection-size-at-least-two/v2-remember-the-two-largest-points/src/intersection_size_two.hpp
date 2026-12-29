#pragma once

#include <algorithm>
#include <vector>

class IntersectionSizeTwo {
public:
    int intersectionSizeTwo(const std::vector<std::vector<int>>& intervals) {
        std::vector<std::vector<int>> sorted = intervals;
        std::stable_sort(sorted.begin(), sorted.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[1] != b[1] ? a[1] < b[1] : b[0] < a[0];
        });
        int size = 0, second = -1, last = -1;
        for (const std::vector<int>& interval : sorted) {
            if (interval[0] <= second) continue;
            if (interval[0] <= last) {
                ++size;
                second = last;
            } else {
                size += 2;
                second = interval[1] - 1;
            }
            last = interval[1];
        }
        return size;
    }
};
