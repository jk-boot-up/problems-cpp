#pragma once

#include <iterator>
#include <vector>

class Shift2DGrid {
public:
    std::vector<std::vector<int>> shiftGrid(std::vector<std::vector<int>> grid, int k) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        while (k-- > 0) {
            int carried = grid[m - 1][n - 1];
            for (std::vector<int>& row : grid) {
                for (int c = 0; c < n; ++c) {
                    int old = row[c];
                    row[c] = carried;
                    carried = old;
                }
            }
        }
        std::vector<std::vector<int>> out;
        for (const std::vector<int>& row : grid) out.push_back(row);
        return out;
    }
};
