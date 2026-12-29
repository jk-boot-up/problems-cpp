#pragma once

#include <iterator>
#include <vector>

class UniquePathsThree {
public:
    int uniquePathsIII(std::vector<std::vector<int>> grid) {
        int left = 0, r = 0, c = 0;
        for (int i = 0; i < std::ssize(grid); ++i) {
            for (int j = 0; j < std::ssize(grid[0]); ++j) {
                if (grid[i][j] >= 0) ++left;
                if (grid[i][j] == 1) {
                    r = i;
                    c = j;
                }
            }
        }
        return walk(grid, r, c, left - 1);
    }

private:
    int walk(std::vector<std::vector<int>>& g, int r, int c, int left) {
        if (r < 0 || c < 0 || r == std::ssize(g) || c == std::ssize(g[0]) || g[r][c] < 0) return 0;
        if (g[r][c] == 2) return left == 0 ? 1 : 0;
        int before = g[r][c];
        g[r][c] = -1;
        int paths = walk(g, r + 1, c, left - 1) + walk(g, r - 1, c, left - 1) + walk(g, r, c + 1, left - 1) +
                    walk(g, r, c - 1, left - 1);
        g[r][c] = before;
        return paths;
    }
};
