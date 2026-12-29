#pragma once

#include <algorithm>
#include <iterator>
#include <optional>
#include <vector>

class CherryPickup {
    std::vector<std::vector<int>> grid;
    std::vector<std::vector<std::vector<std::optional<int>>>> memo;

public:
    int cherryPickup(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        this->grid = grid;
        memo = std::vector<std::vector<std::vector<std::optional<int>>>>(
            n, std::vector<std::vector<std::optional<int>>>(n, std::vector<std::optional<int>>(n)));
        return std::max(0, best(0, 0, 0));
    }

private:
    int best(int r1, int c1, int r2) {
        int n = std::ssize(grid), c2 = r1 + c1 - r2;
        if (r1 == n || c1 == n || r2 == n || c2 == n || grid[r1][c1] < 0 || grid[r2][c2] < 0) return -1'000'000;
        if (r1 == n - 1 && c1 == n - 1) return grid[r1][c1];
        if (memo[r1][c1][r2].has_value()) return *memo[r1][c1][r2];
        int next = std::max(std::max(best(r1 + 1, c1, r2 + 1), best(r1, c1 + 1, r2)),
                            std::max(best(r1 + 1, c1, r2), best(r1, c1 + 1, r2 + 1)));
        return *(memo[r1][c1][r2] = next + grid[r1][c1] + (r1 == r2 ? 0 : grid[r2][c2]));
    }
};
