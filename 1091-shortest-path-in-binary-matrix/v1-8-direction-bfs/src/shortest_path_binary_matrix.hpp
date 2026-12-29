#pragma once

#include <iterator>
#include <queue>
#include <utility>
#include <vector>

class ShortestPathBinaryMatrix {
public:
    int shortestPathBinaryMatrix(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;
        std::vector<std::vector<int>> dist(n, std::vector<int>(n));
        dist[0][0] = 1;
        std::queue<std::vector<int>> queue;
        queue.push({0, 0});
        while (!queue.empty()) {
            std::vector<int> p = std::move(queue.front());
            queue.pop();
            if (p[0] == n - 1 && p[1] == n - 1) return dist[p[0]][p[1]];
            for (int dr = -1; dr <= 1; ++dr)
                for (int dc = -1; dc <= 1; ++dc) {
                    int r = p[0] + dr, c = p[1] + dc;
                    if (r < 0 || c < 0 || r >= n || c >= n || grid[r][c] == 1 || dist[r][c] != 0) continue;
                    dist[r][c] = dist[p[0]][p[1]] + 1;
                    queue.push({r, c});
                }
        }
        return -1;
    }
};
