#pragma once

#include <algorithm>
#include <cmath>
#include <numbers>
#include <vector>

class MaxVisiblePoints {
public:
    int visiblePoints(const std::vector<std::vector<int>>& points, int angle, const std::vector<int>& location) {
        std::vector<double> directions;
        for (const std::vector<int>& p : points) {
            int dx = p[0] - location[0], dy = p[1] - location[1];
            if (dx != 0 || dy != 0) directions.push_back(std::atan2(dy, dx) * 180 / std::numbers::pi);
        }
        int best = 0;
        for (double from : directions) {
            int count = 0;
            for (double x : directions) {
                if (std::fmod(x - from + 360, 360) <= angle + 1e-9) ++count;
            }
            best = std::max(best, count);
        }
        return best + static_cast<int>(points.size() - directions.size());
    }
};
