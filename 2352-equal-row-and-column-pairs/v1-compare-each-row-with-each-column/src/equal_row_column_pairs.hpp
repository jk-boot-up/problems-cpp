#pragma once

#include <iterator>
#include <vector>

class EqualRowColumnPairs {
public:
    int equalPairs(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid), pairs = 0;
        for (int r = 0; r < n; ++r) {
            for (int c = 0; c < n; ++c) {
                int i = 0;
                while (i < n && grid[r][i] == grid[i][c]) ++i;
                if (i == n) ++pairs;
            }
        }
        return pairs;
    }
};
