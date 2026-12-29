#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class PathWithMaximumGold {
public:
    int getMaximumGold(std::vector<std::vector<int>>& grid) {
        int best = 0;
        for (int r = 0; r < std::ssize(grid); ++r)
            for (int c = 0; c < std::ssize(grid[0]); ++c)
                if (grid[r][c] > 0) best = std::max(best, dfs(grid, r, c));
        return best;
    }

private:
    int dfs(std::vector<std::vector<int>>& g, int r, int c) {
        if (r < 0 || c < 0 || r >= std::ssize(g) || c >= std::ssize(g[0]) || g[r][c] == 0) return 0;
        int gold = g[r][c];
        g[r][c] = 0;
        int more = std::max(std::max(dfs(g, r + 1, c), dfs(g, r - 1, c)), std::max(dfs(g, r, c + 1), dfs(g, r, c - 1)));
        g[r][c] = gold;
        return gold + more;
    }
};
