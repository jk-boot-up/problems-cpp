#pragma once

#include <algorithm>
#include <vector>

class MinimumArrows {
public:
    int findMinArrowShots(std::vector<std::vector<int>> points) {
        std::stable_sort(points.begin(), points.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        int arrows = 1, end = points[0][1];
        for (const std::vector<int>& p : points) {
            if (p[0] > end) {
                ++arrows;
                end = p[1];
            } else {
                end = std::min(end, p[1]);
            }
        }
        return arrows;
    }
};
