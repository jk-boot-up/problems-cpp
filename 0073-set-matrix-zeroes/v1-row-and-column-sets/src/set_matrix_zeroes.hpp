#pragma once

#include <iterator>
#include <vector>

class SetMatrixZeroes {
public:
    void setZeroes(std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]);
        std::vector<bool> zeroRow(m);
        std::vector<bool> zeroCol(n);
        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                if (matrix[i][j] == 0) {
                    zeroRow[i] = true;
                    zeroCol[j] = true;
                }
            }
        }
        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                if (zeroRow[i] || zeroCol[j]) matrix[i][j] = 0;
            }
        }
    }
};
