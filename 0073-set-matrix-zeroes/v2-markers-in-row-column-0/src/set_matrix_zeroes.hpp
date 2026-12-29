#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SetMatrixZeroes {
public:
    void setZeroes(std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]);
        bool firstRow = false, firstCol = false;
        for (int j = 0; j < n; ++j)
            if (matrix[0][j] == 0) firstRow = true;
        for (int i = 0; i < m; ++i)
            if (matrix[i][0] == 0) firstCol = true;
        for (int i = 1; i < m; ++i) {
            for (int j = 1; j < n; ++j) {
                if (matrix[i][j] == 0) {
                    matrix[i][0] = 0;
                    matrix[0][j] = 0;
                }
            }
        }
        for (int i = 1; i < m; ++i) {
            for (int j = 1; j < n; ++j) {
                if (matrix[i][0] == 0 || matrix[0][j] == 0) matrix[i][j] = 0;
            }
        }
        if (firstRow) std::fill(matrix[0].begin(), matrix[0].end(), 0);
        if (firstCol)
            for (int i = 0; i < m; ++i) matrix[i][0] = 0;
    }
};
