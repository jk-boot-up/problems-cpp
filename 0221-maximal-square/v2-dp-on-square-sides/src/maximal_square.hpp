#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class MaximalSquare {
public:
    int maximalSquare(const std::vector<std::string>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]), best = 0;
        std::vector<std::vector<int>> side(m + 1, std::vector<int>(n + 1));
        for (int i = 1; i <= m; ++i) {
            for (int j = 1; j <= n; ++j) {
                if (matrix[i - 1][j - 1] == '1') {
                    side[i][j] = 1 + std::min(side[i - 1][j - 1], std::min(side[i - 1][j], side[i][j - 1]));
                    best = std::max(best, side[i][j]);
                }
            }
        }
        return best * best;
    }
};
