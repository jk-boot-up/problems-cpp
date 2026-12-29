#pragma once

#include <iterator>
#include <vector>

class PeakInGrid {
public:
    std::vector<int> findPeakGrid(const std::vector<std::vector<int>>& mat) {
        int r = 0, c = 0, m = std::ssize(mat), n = std::ssize(mat[0]);
        while (true) {
            int x = mat[r][c];
            if (r > 0 && mat[r - 1][c] > x) --r;
            else if (r + 1 < m && mat[r + 1][c] > x) ++r;
            else if (c > 0 && mat[r][c - 1] > x) --c;
            else if (c + 1 < n && mat[r][c + 1] > x) ++c;
            else return {r, c};
        }
    }
};
