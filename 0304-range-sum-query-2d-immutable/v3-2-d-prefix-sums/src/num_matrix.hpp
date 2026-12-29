#pragma once

#include <iterator>
#include <vector>

class NumMatrix {
    std::vector<std::vector<int>> prefix;

public:
    explicit NumMatrix(const std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]);
        prefix = std::vector<std::vector<int>>(m + 1, std::vector<int>(n + 1));
        for (int r = 1; r <= m; ++r)
            for (int c = 1; c <= n; ++c)
                prefix[r][c] = matrix[r - 1][c - 1] + prefix[r - 1][c] + prefix[r][c - 1] - prefix[r - 1][c - 1];
    }

    int sumRegion(int row1, int col1, int row2, int col2) {
        return prefix[row2 + 1][col2 + 1] - prefix[row1][col2 + 1] - prefix[row2 + 1][col1] + prefix[row1][col1];
    }
};
