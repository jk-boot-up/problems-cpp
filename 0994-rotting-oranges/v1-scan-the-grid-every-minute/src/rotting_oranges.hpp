#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class RottingOranges {
public:
    int orangesRotting(std::vector<std::vector<int>> grid) {
        int minutes = 0;
        while (spread(grid, minutes + 2)) ++minutes;
        for (const std::vector<int>& row : grid) {
            if (std::find(row.begin(), row.end(), 1) != row.end()) return -1;
        }
        return minutes;
    }

private:
    bool spread(std::vector<std::vector<int>>& grid, int rotten) {
        const int move[4][2] = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
        bool changed = false;
        for (int r = 0; r < std::ssize(grid); ++r) {
            for (int c = 0; c < std::ssize(grid[0]); ++c) {
                if (grid[r][c] != rotten) continue;
                for (const auto& [dr, dc] : move) {
                    if (infect(grid, r + dr, c + dc, rotten + 1)) changed = true;
                }
            }
        }
        return changed;
    }

    bool infect(std::vector<std::vector<int>>& grid, int r, int c, int value) {
        if (r < 0 || c < 0 || r == std::ssize(grid) || c == std::ssize(grid[0]) || grid[r][c] != 1) return false;
        grid[r][c] = value;
        return true;
    }
};
