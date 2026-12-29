#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class AreaCoveringOnes {
public:
    int minimumArea(const std::vector<std::vector<int>>& grid) {
        int top = std::ssize(grid), bottom = -1, left = std::ssize(grid[0]), right = -1;
        for (int r = 0; r < std::ssize(grid); ++r) {
            for (int c = 0; c < std::ssize(grid[0]); ++c) {
                if (grid[r][c] == 0) continue;
                top = std::min(top, r);
                bottom = r;
                left = std::min(left, c);
                right = std::max(right, c);
            }
        }
        return (bottom - top + 1) * (right - left + 1);
    }
};
