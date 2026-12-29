#pragma once

#include <iterator>
#include <vector>

class IslandPerimeter {
public:
    int islandPerimeter(const std::vector<std::vector<int>>& grid) {
        int land = 0, shared = 0;
        for (int r = 0; r < std::ssize(grid); ++r)
            for (int c = 0; c < std::ssize(grid[0]); ++c) {
                if (grid[r][c] != 1) continue;
                ++land;
                if (r > 0 && grid[r - 1][c] == 1) ++shared;
                if (c > 0 && grid[r][c - 1] == 1) ++shared;
            }
        return 4 * land - 2 * shared;
    }
};
