#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ReshapeMatrix {
public:
    std::vector<std::vector<int>> matrixReshape(const std::vector<std::vector<int>>& mat, int r, int c) {
        int n = std::ssize(mat[0]);
        if (std::ssize(mat) * n != r * c) return mat;
        std::vector<int> flat(r * c);
        for (int i = 0; i < std::ssize(mat); ++i) std::copy_n(mat[i].begin(), n, flat.begin() + i * n);
        std::vector<std::vector<int>> out(r);
        for (int i = 0; i < r; ++i) out[i] = std::vector<int>(flat.begin() + i * c, flat.begin() + ((i + 1) * c));
        return out;
    }
};
