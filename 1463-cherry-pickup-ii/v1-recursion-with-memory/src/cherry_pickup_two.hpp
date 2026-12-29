#pragma once

#include <algorithm>
#include <iterator>
#include <optional>
#include <vector>

class CherryPickupTwo {
    std::vector<std::vector<int>> grid;
    std::vector<std::vector<std::vector<std::optional<int>>>> memo;

public:
    int cherryPickup(const std::vector<std::vector<int>>& grid) {
        this->grid = grid;
        int n = std::ssize(grid[0]);
        memo = std::vector<std::vector<std::vector<std::optional<int>>>>(
            grid.size(), std::vector<std::vector<std::optional<int>>>(n, std::vector<std::optional<int>>(n)));
        return collect(0, 0, n - 1);
    }

private:
    int collect(int r, int a, int b) {
        if (r == std::ssize(grid)) return 0;
        int n = std::ssize(grid[0]);
        if (a < 0 || b < 0 || a == n || b == n) return -1;  // outside: worse than any valid way
        if (memo[r][a][b].has_value()) return *memo[r][a][b];
        int below = 0;
        for (int p = a - 1; p <= a + 1; ++p)
            for (int q = b - 1; q <= b + 1; ++q) below = std::max(below, collect(r + 1, p, q));
        return *(memo[r][a][b] = below + grid[r][a] + (a == b ? 0 : grid[r][b]));
    }
};
