#pragma once

#include <algorithm>
#include <cmath>
#include <vector>

class MaxVisiblePoints {
public:
    int visiblePoints(const std::vector<std::vector<int>>& points, int angle, const std::vector<int>& location) {
        int here = 0, n = 0, best = 0;
        std::vector<double> d(2 * points.size());
        for (const std::vector<int>& p : points) {
            int dx = p[0] - location[0], dy = p[1] - location[1];
            if (dx == 0 && dy == 0) ++here;
            else d[n++] = std::atan2(dy, dx) * 180 / std::acos(-1.0);
        }
        std::sort(d.begin(), d.begin() + n);
        for (int i = 0; i < n; ++i) d[n + i] = d[i] + 360;
        for (int from = 0, to = 0; from < n; ++from) {
            while (to < 2 * n && d[to] - d[from] <= angle + 1e-9) ++to;
            best = std::max(best, to - from);
        }
        return best + here;
    }
};
