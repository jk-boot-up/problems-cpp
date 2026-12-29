#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <utility>
#include <vector>

class MinimumFallingPathSum {
public:
    int minFallingPathSum(const std::vector<std::vector<int>>& matrix) {
        int n = std::ssize(matrix);
        std::vector<int> best = matrix[0];
        for (int r = 1; r < n; ++r) {
            std::vector<int> next(n);
            for (int c = 0; c < n; ++c) {
                int above = best[c];
                if (c > 0) above = std::min(above, best[c - 1]);
                if (c < n - 1) above = std::min(above, best[c + 1]);
                next[c] = matrix[r][c] + above;
            }
            best = std::move(next);
        }
        int ans = INT_MAX;
        for (int v : best) ans = std::min(ans, v);
        return ans;
    }
};
