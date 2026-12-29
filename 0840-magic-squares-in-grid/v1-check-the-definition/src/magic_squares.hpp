#pragma once

#include <iterator>
#include <vector>

class MagicSquares {
public:
    int numMagicSquaresInside(const std::vector<std::vector<int>>& grid) {
        int count = 0;
        for (int r = 0; r + 2 < std::ssize(grid); ++r)
            for (int c = 0; c + 2 < std::ssize(grid[0]); ++c)
                if (isMagic(grid, r, c)) ++count;
        return count;
    }

private:
    bool isMagic(const std::vector<std::vector<int>>& g, int r, int c) {
        int seen = 0, diagonal = 0, other = 0;
        for (int i = 0; i < 3; ++i) {
            int row = 0, column = 0;
            for (int j = 0; j < 3; ++j) {
                seen |= 1 << g[r + i][c + j];
                row += g[r + i][c + j];
                column += g[r + j][c + i];
            }
            if (row != 15 || column != 15) return false;
            diagonal += g[r + i][c + i];
            other += g[r + i][c + 2 - i];
        }
        return seen == 0b1111111110 && diagonal == 15 && other == 15;
    }
};
