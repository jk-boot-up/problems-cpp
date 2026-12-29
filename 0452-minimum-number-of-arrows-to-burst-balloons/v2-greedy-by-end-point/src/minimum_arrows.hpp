#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MinimumArrows {
public:
    int findMinArrowShots(const std::vector<std::vector<int>>& points) {
        std::vector<std::vector<int>> p = points;
        std::stable_sort(p.begin(), p.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        int arrows = 1;
        int x = p[0][1];
        for (int i = 1; i < std::ssize(p); ++i) {
            if (p[i][0] > x) {
                ++arrows;
                x = p[i][1];
            }
        }
        return arrows;
    }
};
