#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class AsFarFromLand {
public:
    int maxDistance(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid), far = 2 * n, best = 0;
        std::vector<std::vector<int>> d(n + 2, std::vector<int>(n + 2, far));
        for (int r = 1; r <= n; ++r)
            for (int c = 1; c <= n; ++c) d[r][c] = grid[r - 1][c - 1] == 1 ? 0 : 1 + std::min(d[r - 1][c], d[r][c - 1]);
        for (int r = n; r >= 1; --r) {
            for (int c = n; c >= 1; --c) {
                d[r][c] = std::min(d[r][c], 1 + std::min(d[r + 1][c], d[r][c + 1]));
                best = std::max(best, d[r][c]);
            }
        }
        return best == 0 || best >= far ? -1 : best;
    }
};
