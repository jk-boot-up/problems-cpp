#pragma once

#include <algorithm>
#include <iterator>
#include <utility>
#include <vector>

class CherryPickupTwo {
public:
    int cherryPickup(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid[0]);
        std::vector<std::vector<int>> best(n, std::vector<int>(n, -1));
        best[0][n - 1] = grid[0][0] + grid[0][n - 1];
        for (int r = 1; r < std::ssize(grid); ++r) {
            std::vector<std::vector<int>> next(n, std::vector<int>(n));
            for (int a = 0; a < n; ++a) {
                for (int b = 0; b < n; ++b) {
                    next[a][b] = -1;
                    if (a > b) continue;
                    for (int p = std::max(0, a - 1); p <= std::min(n - 1, a + 1); ++p)
                        for (int q = std::max(0, b - 1); q <= std::min(n - 1, b + 1); ++q)
                            next[a][b] = std::max(next[a][b], best[p][q]);
                    if (next[a][b] >= 0) next[a][b] += a == b ? grid[r][a] : grid[r][a] + grid[r][b];
                }
            }
            best = std::move(next);
        }
        int max = 0;
        for (const std::vector<int>& row : best)
            for (int x : row) max = std::max(max, x);
        return max;
    }
};
