#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class Heaters {
public:
    int findRadius(const std::vector<int>& houses, std::vector<int> heaters) {
        std::sort(heaters.begin(), heaters.end());
        int radius = 0;
        for (int h : houses) {
            auto at = std::lower_bound(heaters.begin(), heaters.end(), h);  // first heater at or after the house
            int right = at != heaters.end() ? *at - h : INT_MAX;
            int left = at != heaters.begin() ? h - *(at - 1) : INT_MAX;
            radius = std::max(radius, std::min(left, right));
        }
        return radius;
    }
};
