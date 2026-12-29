#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

class SpiralWalk {
public:
    std::vector<std::vector<int>> spiralMatrixIII(int rows, int cols, int rStart, int cStart) {
        std::vector<std::vector<int>> cells(rows * cols);
        for (int i = 0; i < std::ssize(cells); ++i) cells[i] = {i / cols, i % cols};
        std::stable_sort(cells.begin(), cells.end(), [&](const std::vector<int>& a, const std::vector<int>& b) {
            return number(a[0] - rStart, a[1] - cStart) < number(b[0] - rStart, b[1] - cStart);
        });
        return cells;
    }

private:
    int number(int dr, int dc) {
        int k = std::max(std::abs(dr), std::abs(dc));
        if (k == 0) return 0;
        int inner = (2 * k - 1) * (2 * k - 1);
        if (dc == k && dr > -k) return inner + dr + k - 1;
        if (dr == k) return inner + 2 * k - 1 + k - dc;
        if (dc == -k) return inner + 4 * k - 1 + k - dr;
        return inner + 6 * k - 1 + dc + k;
    }
};
