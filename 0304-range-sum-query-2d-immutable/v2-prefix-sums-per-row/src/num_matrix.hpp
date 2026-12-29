#pragma once

#include <iterator>
#include <vector>

class NumMatrix {
    std::vector<std::vector<int>> sums;

public:
    explicit NumMatrix(const std::vector<std::vector<int>>& matrix) {
        sums = std::vector<std::vector<int>>(matrix.size(), std::vector<int>(matrix[0].size() + 1));
        for (int r = 0; r < std::ssize(matrix); ++r)
            for (int c = 0; c < std::ssize(matrix[0]); ++c) sums[r][c + 1] = sums[r][c] + matrix[r][c];
    }

    int sumRegion(int row1, int col1, int row2, int col2) {
        int sum = 0;
        for (int r = row1; r <= row2; ++r) sum += sums[r][col2 + 1] - sums[r][col1];
        return sum;
    }
};
