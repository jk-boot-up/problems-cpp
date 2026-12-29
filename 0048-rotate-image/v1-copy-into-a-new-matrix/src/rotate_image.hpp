#pragma once

#include <iterator>
#include <vector>

class RotateImage {
public:
    void rotate(std::vector<std::vector<int>>& matrix) {
        int n = std::ssize(matrix);
        std::vector<std::vector<int>> rotated(n, std::vector<int>(n));
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                rotated[j][n - 1 - i] = matrix[i][j];
            }
        }
        for (int i = 0; i < n; ++i) {
            matrix[i] = rotated[i];
        }
    }
};
