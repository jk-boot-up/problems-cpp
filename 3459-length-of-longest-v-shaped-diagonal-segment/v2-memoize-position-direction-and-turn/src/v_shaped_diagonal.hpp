#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class VShapedDiagonal {
    inline static const std::vector<int> DR = {1, 1, -1, -1};  // clockwise
    inline static const std::vector<int> DC = {1, -1, -1, 1};
    std::vector<std::vector<int>> grid;
    std::vector<std::vector<std::vector<int>>> memo;

public:
    int lenOfVDiagonal(const std::vector<std::vector<int>>& grid) {
        this->grid = grid;
        memo = std::vector<std::vector<std::vector<int>>>(
            grid.size(), std::vector<std::vector<int>>(grid[0].size(), std::vector<int>(8)));
        int best = 0;
        for (int r = 0; r < std::ssize(grid); ++r)
            for (int c = 0; c < std::ssize(grid[0]); ++c)
                for (int d = 0; d < 4 && grid[r][c] == 1; ++d)
                    best = std::max(best, 1 + go(r + DR[d], c + DC[d], 2, d, false));
        return best;
    }

private:
    int go(int r, int c, int expected, int d, bool turned) {
        if (r < 0 || c < 0 || r == std::ssize(grid) || c == std::ssize(grid[0]) || grid[r][c] != expected) return 0;
        int state = turned ? d + 4 : d;
        if (memo[r][c][state] > 0) return memo[r][c][state];
        int length = go(r + DR[d], c + DC[d], 2 - expected, d, turned);
        if (!turned) {
            int e = (d + 1) % 4;
            length = std::max(length, go(r + DR[e], c + DC[e], 2 - expected, e, true));
        }
        return memo[r][c][state] = 1 + length;
    }
};
