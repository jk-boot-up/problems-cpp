#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class VShapedDiagonal {
    inline static const std::vector<int> DR = {1, 1, -1, -1};  // clockwise
    inline static const std::vector<int> DC = {1, -1, -1, 1};

public:
    int lenOfVDiagonal(const std::vector<std::vector<int>>& grid) {
        int best = 0;
        for (int r = 0; r < std::ssize(grid); ++r) {
            for (int c = 0; c < std::ssize(grid[0]); ++c) {
                if (grid[r][c] != 1) continue;
                best = std::max(best, 1);
                for (int d = 0; d < 4; ++d) {
                    int first = arm(grid, r, c, d, 2);
                    for (int k = 1; k <= first; ++k) {
                        int second = arm(grid, r + k * DR[d], c + k * DC[d], (d + 1) % 4, k % 2 == 1 ? 0 : 2);
                        best = std::max(best, 1 + std::max(first, k + second));
                    }
                }
            }
        }
        return best;
    }

private:
    int arm(const std::vector<std::vector<int>>& grid, int r, int c, int d, int expected) {
        for (int length = 0;; ++length, expected = 2 - expected) {
            r += DR[d];
            c += DC[d];
            if (r < 0 || c < 0 || r == std::ssize(grid) || c == std::ssize(grid[0]) || grid[r][c] != expected)
                return length;
        }
    }
};
