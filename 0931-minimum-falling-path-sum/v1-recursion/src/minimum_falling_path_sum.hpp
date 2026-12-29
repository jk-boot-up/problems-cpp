#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MinimumFallingPathSum {
public:
    int minFallingPathSum(const std::vector<std::vector<int>>& matrix) {
        int best = INT_MAX;
        for (int c = 0; c < std::ssize(matrix); ++c) best = std::min(best, fall(matrix, 0, c));
        return best;
    }

private:
    int fall(const std::vector<std::vector<int>>& m, int r, int c) {
        if (r == std::ssize(m)) return 0;
        int below = INT_MAX;
        for (int next = std::max(0, c - 1); next <= std::min(static_cast<int>(m.size()) - 1, c + 1); ++next)
            below = std::min(below, fall(m, r + 1, next));
        return m[r][c] + below;
    }
};
