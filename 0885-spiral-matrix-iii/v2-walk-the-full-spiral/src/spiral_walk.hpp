#pragma once

#include <iterator>
#include <vector>

class SpiralWalk {
public:
    std::vector<std::vector<int>> spiralMatrixIII(int rows, int cols, int rStart, int cStart) {
        std::vector<std::vector<int>> out(rows * cols);
        int r = rStart, c = cStart, dr = 0, dc = 1, found = 0;
        out[found++] = {r, c};
        for (int side = 0; found < std::ssize(out); ++side) {
            for (int step = 0; step < side / 2 + 1; ++step) {
                r += dr;
                c += dc;
                if (r >= 0 && r < rows && c >= 0 && c < cols) out[found++] = {r, c};
            }
            int t = dr;
            dr = dc;
            dc = -t;
        }
        return out;
    }
};
