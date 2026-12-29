#pragma once

#include <iterator>
#include <utility>
#include <vector>

class MatrixRotation {
public:
    bool findRotation(std::vector<std::vector<int>> mat, const std::vector<std::vector<int>>& target) {
        int n = std::ssize(mat);
        for (int turn = 0; turn < 4; ++turn) {
            if (mat == target) return true;
            std::vector<std::vector<int>> rotated(n, std::vector<int>(n));
            for (int r = 0; r < n; ++r)
                for (int c = 0; c < n; ++c) rotated[c][n - 1 - r] = mat[r][c];
            mat = std::move(rotated);
        }
        return false;
    }
};
