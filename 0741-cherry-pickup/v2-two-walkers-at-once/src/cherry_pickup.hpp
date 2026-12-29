#pragma once

#include <algorithm>
#include <iterator>
#include <utility>
#include <vector>

class CherryPickup {
public:
    int cherryPickup(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid), none = -1'000'000;
        std::vector<std::vector<int>> dp(n, std::vector<int>(n, none));
        dp[0][0] = grid[0][0];
        for (int t = 1; t <= 2 * n - 2; ++t) {
            std::vector<std::vector<int>> next(n, std::vector<int>(n, none));
            for (int a = std::max(0, t - n + 1); a <= std::min(n - 1, t); ++a) {
                for (int b = a; b <= std::min(n - 1, t); ++b) {
                    int ga = grid[a][t - a], gb = grid[b][t - b];
                    if (ga < 0 || gb < 0) continue;
                    int best = dp[a][b];
                    if (a > 0) best = std::max(best, dp[a - 1][b]);
                    if (b > a) best = std::max(best, dp[a][b - 1]);
                    if (a > 0) best = std::max(best, dp[a - 1][b - 1]);
                    next[a][b] = best + (a == b ? ga : ga + gb);
                }
            }
            dp = std::move(next);
        }
        return std::max(0, dp[n - 1][n - 1]);
    }
};
