#pragma once

#include <vector>

class SpiralMatrixII {
public:
    std::vector<std::vector<int>> generateMatrix(int n) {
        std::vector<std::vector<int>> matrix(n, std::vector<int>(n));
        int r = 0, c = 0, dr = 0, dc = 1;
        for (int value = 1; value <= n * n; ++value) {
            matrix[r][c] = value;
            int a = r + dr, b = c + dc;
            if (a < 0 || b < 0 || a == n || b == n || matrix[a][b] != 0) {
                int t = dr;
                dr = dc;
                dc = -t;
            }
            r += dr;
            c += dc;
        }
        return matrix;
    }
};
