#pragma once

#include <iterator>
#include <vector>

class DiagonalTraverse {
public:
    std::vector<int> findDiagonalOrder(const std::vector<std::vector<int>>& mat) {
        int m = std::ssize(mat), n = std::ssize(mat[0]);
        std::vector<std::vector<int>> diagonals(m + n - 1);
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) diagonals[r + c].push_back(mat[r][c]);
        }
        std::vector<int> out;
        for (int d = 0; d < std::ssize(diagonals); ++d) {
            const std::vector<int>& diagonal = diagonals[d];
            if (d % 2 == 0) out.insert(out.end(), diagonal.rbegin(), diagonal.rend());
            else out.insert(out.end(), diagonal.begin(), diagonal.end());
        }
        return out;
    }
};
