#pragma once

#include <iterator>
#include <vector>

class IslandPerimeter {
public:
    int islandPerimeter(const std::vector<std::vector<int>>& grid) {
        int perimeter = 0;
        for (int r = 0; r < std::ssize(grid); ++r) {
            for (int c = 0; c < std::ssize(grid[0]); ++c) {
                if (grid[r][c] == 0) continue;
                perimeter +=
                    water(grid, r - 1, c) + water(grid, r + 1, c) + water(grid, r, c - 1) + water(grid, r, c + 1);
            }
        }
        return perimeter;
    }

private:
    int water(const std::vector<std::vector<int>>& grid, int r, int c) {
        return r < 0 || c < 0 || r == std::ssize(grid) || c == std::ssize(grid[0]) || grid[r][c] == 0 ? 1 : 0;
    }
};
