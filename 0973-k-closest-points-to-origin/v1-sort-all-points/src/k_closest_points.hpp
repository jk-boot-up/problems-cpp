#pragma once

#include <algorithm>
#include <vector>

class KClosestPoints {
public:
    std::vector<std::vector<int>> kClosest(std::vector<std::vector<int>> points, int k) {
        auto distance = [](const std::vector<int>& p) { return p[0] * p[0] + p[1] * p[1]; };
        std::sort(points.begin(), points.end(),
                  [&](const std::vector<int>& a, const std::vector<int>& b) { return distance(a) < distance(b); });
        points.resize(k);
        return points;
    }
};
