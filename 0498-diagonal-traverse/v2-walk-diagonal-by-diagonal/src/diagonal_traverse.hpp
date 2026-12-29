#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class DiagonalTraverse {
public:
    std::vector<int> findDiagonalOrder(const std::vector<std::vector<int>>& mat) {
        int m = std::ssize(mat), n = std::ssize(mat[0]), k = 0;
        std::vector<int> out(m * n);
        for (int d = 0; d < m + n - 1; ++d) {
            bool up = d % 2 == 0;
            int r = up ? std::min(d, m - 1) : std::max(0, d - n + 1);
            for (int c = d - r; r >= 0 && c >= 0 && r < m && c < n; r += up ? -1 : 1, c = d - r) out[k++] = mat[r][c];
        }
        return out;
    }
};
