#pragma once

#include <iterator>
#include <vector>

class MatrixDiagonalSum {
public:
    int diagonalSum(const std::vector<std::vector<int>>& mat) {
        int n = std::ssize(mat), sum = 0;
        for (int r = 0; r < n; ++r)
            for (int c = 0; c < n; ++c)
                if (r == c || r + c == n - 1) sum += mat[r][c];
        return sum;
    }
};
