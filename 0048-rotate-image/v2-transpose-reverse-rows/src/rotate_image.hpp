#pragma once

#include <iterator>
#include <utility>
#include <vector>

class RotateImage {
public:
    void rotate(std::vector<std::vector<int>>& matrix) {
        int n = std::ssize(matrix);
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j) {
                std::swap(matrix[i][j], matrix[j][i]);
            }
        }
        for (std::vector<int>& row : matrix) {
            for (int l = 0, r = n - 1; l < r; ++l, --r) {
                std::swap(row[l], row[r]);
            }
        }
    }
};
