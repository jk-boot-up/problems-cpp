#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

class Heaters {
public:
    int findRadius(std::vector<int> houses, std::vector<int> heaters) {
        std::sort(houses.begin(), houses.end());
        std::sort(heaters.begin(), heaters.end());
        int radius = 0, j = 0;
        for (int h : houses) {
            while (j + 1 < std::ssize(heaters) && std::abs(heaters[j + 1] - h) <= std::abs(heaters[j] - h)) ++j;
            radius = std::max(radius, std::abs(heaters[j] - h));
        }
        return radius;
    }
};
