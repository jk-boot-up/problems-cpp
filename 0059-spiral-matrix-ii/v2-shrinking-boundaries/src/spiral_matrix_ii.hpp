#pragma once

#include <vector>

class SpiralMatrixII {
public:
    std::vector<std::vector<int>> generateMatrix(int n) {
        std::vector<std::vector<int>> m(n, std::vector<int>(n));
        int top = 0, bottom = n - 1, left = 0, right = n - 1, v = 1;
        while (v <= n * n) {
            for (int c = left; c <= right; ++c) m[top][c] = v++;
            ++top;
            for (int r = top; r <= bottom; ++r) m[r][right] = v++;
            --right;
            for (int c = right; c >= left; --c) m[bottom][c] = v++;
            --bottom;
            for (int r = bottom; r >= top; --r) m[r][left] = v++;
            ++left;
        }
        return m;
    }
};
