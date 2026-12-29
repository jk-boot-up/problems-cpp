#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class MaximalRectangle {
public:
    int maximalRectangle(const std::vector<std::string>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]), best = 0;
        std::vector<std::vector<int>> width(m, std::vector<int>(n));
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (matrix[r][c] == '0') continue;
                width[r][c] = c == 0 ? 1 : width[r][c - 1] + 1;
                int narrow = n;
                for (int top = r; top >= 0 && width[top][c] > 0; --top) {
                    narrow = std::min(narrow, width[top][c]);
                    best = std::max(best, narrow * (r - top + 1));
                }
            }
        }
        return best;
    }
};
