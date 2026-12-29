#pragma once

#include <vector>

class VisitAllPoints {
public:
    int minTimeToVisitAllPoints(const std::vector<std::vector<int>>& points) {
        int x = points[0][0], y = points[0][1], time = 0;
        for (const std::vector<int>& p : points) {
            while (x != p[0] || y != p[1]) {
                x += (p[0] > x) - (p[0] < x);
                y += (p[1] > y) - (p[1] < y);
                ++time;
            }
        }
        return time;
    }
};
