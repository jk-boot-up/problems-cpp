#pragma once

#include <iterator>
#include <vector>

class Shift2DGrid {
public:
    std::vector<std::vector<int>> shiftGrid(const std::vector<std::vector<int>>& grid, int k) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), total = m * n;
        std::vector<int> flat(total);
        for (int i = 0; i < total; ++i) flat[(i + k) % total] = grid[i / n][i % n];
        std::vector<std::vector<int>> out;
        for (int r = 0; r < m; ++r) out.push_back(std::vector<int>(flat.begin() + (r * n), flat.begin() + (r * n + n)));
        return out;
    }
};
