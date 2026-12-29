#pragma once

#include <iterator>
#include <queue>
#include <utility>
#include <vector>

class ShortestPathObstacles {
public:
    int shortestPath(const std::vector<std::vector<int>>& grid, int k) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        if (k >= m + n - 3) return m + n - 2;
        std::vector<std::vector<int>> best(m, std::vector<int>(n, -1));
        best[0][0] = k;
        std::queue<std::vector<int>> queue;
        queue.push({0, 0, k});
        std::vector<int> d = {0, 1, 0, -1, 0};
        for (int steps = 0; !queue.empty(); ++steps) {
            for (int size = std::ssize(queue); size > 0; --size) {
                std::vector<int> s = std::move(queue.front());
                queue.pop();
                if (s[0] == m - 1 && s[1] == n - 1) return steps;
                for (int i = 0; i < 4; ++i) {
                    int r = s[0] + d[i], c = s[1] + d[i + 1];
                    if (r < 0 || c < 0 || r == m || c == n) continue;
                    int left = s[2] - grid[r][c];
                    if (left <= best[r][c]) continue;
                    best[r][c] = left;
                    queue.push({r, c, left});
                }
            }
        }
        return -1;
    }
};
