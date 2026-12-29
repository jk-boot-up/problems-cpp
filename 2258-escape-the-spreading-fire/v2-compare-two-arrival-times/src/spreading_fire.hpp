#pragma once

#include <iterator>
#include <queue>
#include <utility>
#include <vector>

class SpreadingFire {
public:
    int maximumMinutes(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<int>> fire = times(grid, true);
        std::vector<std::vector<int>> person = times(grid, false);
        if (person[m - 1][n - 1] < 0) return -1;
        if (fire[m - 1][n - 1] < 0) return 1'000'000'000;
        int spare = fire[m - 1][n - 1] - person[m - 1][n - 1];
        if (spare < 0) return -1;
        bool above = person[m - 2][n - 1] >= 0 && fire[m - 2][n - 1] - person[m - 2][n - 1] > spare;
        bool left = person[m - 1][n - 2] >= 0 && fire[m - 1][n - 2] - person[m - 1][n - 2] > spare;
        return above || left ? spare : spare - 1;
    }

private:
    std::vector<std::vector<int>> times(const std::vector<std::vector<int>>& grid, bool fire) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<int>> time(m, std::vector<int>(n));
        std::queue<std::vector<int>> queue;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                time[r][c] = -1;
                if (fire ? grid[r][c] != 1 : r + c > 0) continue;
                time[r][c] = 0;
                queue.push({r, c});
            }
        }
        while (!queue.empty()) {
            std::vector<int> cell = std::move(queue.front());
            queue.pop();
            for (int d = 0; d < 4; ++d) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || grid[r][c] != 0 || time[r][c] >= 0) continue;
                time[r][c] = time[cell[0]][cell[1]] + 1;
                queue.push({r, c});
            }
        }
        return time;
    }
};
