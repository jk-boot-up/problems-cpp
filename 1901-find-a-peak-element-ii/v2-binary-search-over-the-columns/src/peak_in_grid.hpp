#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class PeakInGrid {
public:
    std::vector<int> findPeakGrid(const std::vector<std::vector<int>>& mat) {
        int lo = 0, hi = std::ssize(mat[0]) - 1;
        while (true) {
            int c = std::midpoint(lo, hi), r = 0;
            for (int i = 1; i < std::ssize(mat); ++i)
                if (mat[i][c] > mat[r][c]) r = i;
            if (c > lo && mat[r][c - 1] > mat[r][c]) hi = c - 1;
            else if (c < hi && mat[r][c + 1] > mat[r][c]) lo = c + 1;
            else return {r, c};
        }
    }
};
