#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MinimumPathSum {
public:
    int minPathSum(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<int>> dp(m, std::vector<int>(n));
        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                int best = (i == 0 && j == 0) ? 0 : INT_MAX;
                if (i > 0) best = std::min(best, dp[i - 1][j]);
                if (j > 0) best = std::min(best, dp[i][j - 1]);
                dp[i][j] = best + grid[i][j];
            }
        }
        return dp[m - 1][n - 1];
    }
};
