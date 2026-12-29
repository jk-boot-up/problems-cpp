#pragma once

#include <iterator>
#include <queue>
#include <utility>
#include <vector>

class RottingOranges {
public:
    int orangesRotting(std::vector<std::vector<int>> grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), fresh = 0;
        std::queue<std::vector<int>> queue;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (grid[r][c] == 2) queue.push({r, c});
                else if (grid[r][c] == 1) ++fresh;
            }
        }
        int minutes = 0;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (fresh > 0 && !queue.empty()) {
            ++minutes;
            for (int size = std::ssize(queue); size > 0; --size) {
                std::vector<int> cell = std::move(queue.front());
                queue.pop();
                for (const std::vector<int>& d : dirs) {
                    int r = cell[0] + d[0], c = cell[1] + d[1];
                    if (r >= 0 && r < m && c >= 0 && c < n && grid[r][c] == 1) {
                        grid[r][c] = 2;
                        --fresh;
                        queue.push({r, c});
                    }
                }
            }
        }
        return fresh == 0 ? minutes : -1;
    }
};
