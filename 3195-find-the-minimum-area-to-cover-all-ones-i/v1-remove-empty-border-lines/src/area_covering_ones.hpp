#pragma once

#include <iterator>
#include <vector>

class AreaCoveringOnes {
public:
    int minimumArea(const std::vector<std::vector<int>>& grid) {
        int top = 0, bottom = std::ssize(grid) - 1, left = 0, right = std::ssize(grid[0]) - 1;
        while (empty(grid, top, top, left, right)) ++top;
        while (empty(grid, bottom, bottom, left, right)) --bottom;
        while (empty(grid, top, bottom, left, left)) ++left;
        while (empty(grid, top, bottom, right, right)) --right;
        return (bottom - top + 1) * (right - left + 1);
    }

private:
    bool empty(const std::vector<std::vector<int>>& grid, int top, int bottom, int left, int right) {
        for (int r = top; r <= bottom; ++r)
            for (int c = left; c <= right; ++c)
                if (grid[r][c] == 1) return false;
        return true;
    }
};
