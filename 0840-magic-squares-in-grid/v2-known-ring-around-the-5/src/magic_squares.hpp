#pragma once

#include <iterator>
#include <string>
#include <vector>

class MagicSquares {
    inline static const std::string CYCLE = "8167294381672943";
    inline static const std::string BACKWARDS = "3492761834927618";
    inline static const std::vector<std::vector<int>> RING = {{0, 0}, {0, 1}, {0, 2}, {1, 2},
                                                              {2, 2}, {2, 1}, {2, 0}, {1, 0}};

public:
    int numMagicSquaresInside(const std::vector<std::vector<int>>& grid) {
        int count = 0;
        for (int r = 0; r + 2 < std::ssize(grid); ++r) {
            for (int c = 0; c + 2 < std::ssize(grid[0]); ++c) {
                if (grid[r + 1][c + 1] != 5 || grid[r][c] % 2 == 1) continue;
                std::string ring;
                for (const std::vector<int>& d : RING) ring += std::to_string(grid[r + d[0]][c + d[1]]);
                if (std::ssize(ring) == 8 &&
                    (CYCLE.find(ring) != std::string::npos || BACKWARDS.find(ring) != std::string::npos))
                    ++count;
            }
        }
        return count;
    }
};
