#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

class VisitAllPoints {
public:
    int minTimeToVisitAllPoints(const std::vector<std::vector<int>>& points) {
        int time = 0;
        for (int i = 1; i < std::ssize(points); ++i) {
            int dx = std::abs(points[i][0] - points[i - 1][0]), dy = std::abs(points[i][1] - points[i - 1][1]);
            time += std::max(dx, dy);
        }
        return time;
    }
};
