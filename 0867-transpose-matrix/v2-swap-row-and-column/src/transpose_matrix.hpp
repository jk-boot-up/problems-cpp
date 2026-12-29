#pragma once

#include <iterator>
#include <vector>

class TransposeMatrix {
public:
    std::vector<std::vector<int>> transpose(const std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]);
        std::vector<std::vector<int>> out(n, std::vector<int>(m));
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c) out[c][r] = matrix[r][c];
        return out;
    }
};
