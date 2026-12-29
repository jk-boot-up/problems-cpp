#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>
#include <vector>

class Heaters {
public:
    int findRadius(const std::vector<int>& houses, const std::vector<int>& heaters) {
        int radius = 0;
        for (int h : houses) {
            int nearest = INT_MAX;
            for (int x : heaters) nearest = std::min(nearest, std::abs(x - h));
            radius = std::max(radius, nearest);
        }
        return radius;
    }
};
