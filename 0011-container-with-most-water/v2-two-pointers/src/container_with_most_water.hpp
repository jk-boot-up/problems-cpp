#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ContainerWithMostWater {
public:
    int maxArea(const std::vector<int>& height) {
        int l = 0, r = std::ssize(height) - 1, best = 0;
        while (l < r) {
            best = std::max(best, std::min(height[l], height[r]) * (r - l));
            if (height[l] < height[r]) {
                ++l;
            } else {
                --r;
            }
        }
        return best;
    }
};
