#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestIncreasingPath {
    inline static const std::vector<std::vector<int>> DIRS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

public:
    int longestIncreasingPath(const std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]), best = 0;
        std::vector<std::vector<int>> memo(m, std::vector<int>(n));
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) best = std::max(best, dfs(matrix, r, c, memo));
        }
        return best;
    }

private:
    int dfs(const std::vector<std::vector<int>>& g, int r, int c, std::vector<std::vector<int>>& memo) {
        if (memo[r][c] != 0) return memo[r][c];
        int best = 1;
        for (const std::vector<int>& d : DIRS) {
            int nr = r + d[0], nc = c + d[1];
            if (nr >= 0 && nr < std::ssize(g) && nc >= 0 && nc < std::ssize(g[0]) && g[nr][nc] > g[r][c]) {
                best = std::max(best, 1 + dfs(g, nr, nc, memo));
            }
        }
        return memo[r][c] = best;
    }
};
