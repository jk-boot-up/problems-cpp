#pragma once

#include <vector>

class UniquePathsII {
public:
    int uniquePathsWithObstacles(const std::vector<std::vector<int>>& obstacleGrid) {
        return ways(obstacleGrid, static_cast<int>(obstacleGrid.size()) - 1,
                    static_cast<int>(obstacleGrid[0].size()) - 1);
    }

private:
    int ways(const std::vector<std::vector<int>>& grid, int r, int c) {
        if (r < 0 || c < 0 || grid[r][c] == 1) return 0;
        if (r == 0 && c == 0) return 1;
        return ways(grid, r - 1, c) + ways(grid, r, c - 1);
    }
};
