#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ZeroOneMatrix {
public:
    std::vector<std::vector<int>> updateMatrix(const std::vector<std::vector<int>>& mat) {
        int m = std::ssize(mat), n = std::ssize(mat[0]), far = m + n;
        std::vector<std::vector<int>> d(m, std::vector<int>(n));
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (mat[r][c] == 0) continue;
                d[r][c] = far;
                if (r > 0) d[r][c] = std::min(d[r][c], d[r - 1][c] + 1);
                if (c > 0) d[r][c] = std::min(d[r][c], d[r][c - 1] + 1);
            }
        }
        for (int r = m - 1; r >= 0; --r) {
            for (int c = n - 1; c >= 0; --c) {
                if (r < m - 1) d[r][c] = std::min(d[r][c], d[r + 1][c] + 1);
                if (c < n - 1) d[r][c] = std::min(d[r][c], d[r][c + 1] + 1);
            }
        }
        return d;
    }
};
