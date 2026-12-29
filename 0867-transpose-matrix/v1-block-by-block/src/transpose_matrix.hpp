#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class TransposeMatrix {
public:
    std::vector<std::vector<int>> transpose(const std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]), block = 32;
        std::vector<std::vector<int>> out(n, std::vector<int>(m));
        for (int top = 0; top < m; top += block)
            for (int left = 0; left < n; left += block)
                for (int r = top; r < std::min(m, top + block); ++r)
                    for (int c = left; c < std::min(n, left + block); ++c) out[c][r] = matrix[r][c];
        return out;
    }
};
