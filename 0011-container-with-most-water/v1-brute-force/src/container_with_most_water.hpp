#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ContainerWithMostWater {
public:
    int maxArea(const std::vector<int>& height) {
        int best = 0;
        for (int i = 0; i < std::ssize(height); ++i) {
            for (int j = i + 1; j < std::ssize(height); ++j) {
                best = std::max(best, std::min(height[i], height[j]) * (j - i));
            }
        }
        return best;
    }
};
