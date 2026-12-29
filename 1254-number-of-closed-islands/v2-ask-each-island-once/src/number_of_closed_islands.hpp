#pragma once

#include <iterator>
#include <vector>

class NumberOfClosedIslands {
public:
    int closedIsland(std::vector<std::vector<int>> grid) {
        int closed = 0;
        for (int r = 0; r < std::ssize(grid); ++r)
            for (int c = 0; c < std::ssize(grid[0]); ++c)
                if (grid[r][c] == 0 && enclosed(grid, r, c)) ++closed;
        return closed;
    }

private:
    bool enclosed(std::vector<std::vector<int>>& grid, int r, int c) {
        if (r < 0 || c < 0 || r == std::ssize(grid) || c == std::ssize(grid[0])) return false;
        if (grid[r][c] != 0) return true;
        grid[r][c] = 2;
        bool below = enclosed(grid, r + 1, c), above = enclosed(grid, r - 1, c);
        bool right = enclosed(grid, r, c + 1), left = enclosed(grid, r, c - 1);
        return below && above && right && left;
    }
};
