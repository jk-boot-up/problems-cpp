#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class WriteLetterY {
public:
    int minimumOperationsToWriteY(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid), keep = 0;
        std::vector<int> inside(3);
        std::vector<int> outside(3);
        for (int r = 0; r < n; ++r) {
            for (int c = 0; c < n; ++c) {
                bool y = r <= n / 2 ? c == r || c == n - 1 - r : c == n / 2;
                ++(y ? inside : outside)[grid[r][c]];
            }
        }
        for (int a = 0; a < 3; ++a)
            for (int b = 0; b < 3; ++b)
                if (a != b) keep = std::max(keep, inside[a] + outside[b]);
        return n * n - keep;
    }
};
