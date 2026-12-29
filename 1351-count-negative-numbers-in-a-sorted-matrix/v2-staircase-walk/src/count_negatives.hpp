#pragma once

#include <iterator>
#include <vector>

class CountNegatives {
public:
    int countNegatives(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), r = m - 1, c = 0, count = 0;
        while (r >= 0 && c < n) {
            if (grid[r][c] < 0) {
                count += n - c;
                --r;
            } else ++c;
        }
        return count;
    }
};
