#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MakingALargeIsland {
public:
    int largestIsland(std::vector<std::vector<int>> grid) {
        int n = std::ssize(grid), best = 0;
        bool full = true;
        for (int r = 0; r < n; ++r) {
            for (int c = 0; c < n; ++c) {
                if (grid[r][c] == 1) continue;
                full = false;
                grid[r][c] = 1;
                std::vector<std::vector<bool>> seen(n, std::vector<bool>(n));
                best = std::max(best, count(grid, r, c, seen));
                grid[r][c] = 0;
            }
        }
        return full ? n * n : best;
    }

private:
    int count(const std::vector<std::vector<int>>& g, int r, int c, std::vector<std::vector<bool>>& seen) {
        if (r < 0 || c < 0 || r == std::ssize(g) || c == std::ssize(g) || g[r][c] == 0 || seen[r][c]) return 0;
        seen[r][c] = true;
        return 1 + count(g, r + 1, c, seen) + count(g, r - 1, c, seen) + count(g, r, c + 1, seen) +
               count(g, r, c - 1, seen);
    }
};
