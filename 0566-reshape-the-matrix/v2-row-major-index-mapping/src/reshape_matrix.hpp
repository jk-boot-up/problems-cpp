#pragma once

#include <iterator>
#include <vector>

class ReshapeMatrix {
public:
    std::vector<std::vector<int>> matrixReshape(const std::vector<std::vector<int>>& mat, int r, int c) {
        int m = std::ssize(mat), n = std::ssize(mat[0]);
        if (m * n != r * c) return mat;
        std::vector<std::vector<int>> out(r, std::vector<int>(c));
        for (int k = 0; k < m * n; ++k) out[k / c][k % c] = mat[k / n][k % n];
        return out;
    }
};
