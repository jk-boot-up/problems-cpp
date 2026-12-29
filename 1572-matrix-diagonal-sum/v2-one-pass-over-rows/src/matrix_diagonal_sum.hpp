#pragma once

#include <iterator>
#include <vector>

class MatrixDiagonalSum {
public:
    int diagonalSum(const std::vector<std::vector<int>>& mat) {
        int n = std::ssize(mat), sum = 0;
        for (int i = 0; i < n; ++i) {
            sum += mat[i][i];
            if (i != n - 1 - i) sum += mat[i][n - 1 - i];
        }
        return sum;
    }
};
