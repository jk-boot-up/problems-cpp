#pragma once

#include <iterator>
#include <queue>
#include <string>
#include <utility>
#include <vector>

class NumberOfIslands {
public:
    int numIslands(std::vector<std::string> grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), islands = 0;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (grid[r][c] != '1') continue;
                ++islands;
                std::queue<std::vector<int>> queue;
                queue.push({r, c});
                grid[r][c] = '0';
                while (!queue.empty()) {
                    std::vector<int> cell = std::move(queue.front());
                    queue.pop();
                    for (const std::vector<int>& d : dirs) {
                        int nr = cell[0] + d[0], nc = cell[1] + d[1];
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] == '1') {
                            grid[nr][nc] = '0';
                            queue.push({nr, nc});
                        }
                    }
                }
            }
        }
        return islands;
    }
};
