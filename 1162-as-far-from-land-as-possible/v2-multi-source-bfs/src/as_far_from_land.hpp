#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <utility>
#include <vector>

class AsFarFromLand {
public:
    int maxDistance(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        std::vector<std::vector<int>> dist(n, std::vector<int>(n));
        std::queue<std::vector<int>> queue;
        for (int r = 0; r < n; ++r)
            for (int c = 0; c < n; ++c) {
                if (grid[r][c] == 1) queue.push({r, c});
                else dist[r][c] = -1;
            }
        if (queue.empty() || std::ssize(queue) == n * n) return -1;
        int best = 0;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!queue.empty()) {
            std::vector<int> p = std::move(queue.front());
            queue.pop();
            for (const std::vector<int>& d : dirs) {
                int r = p[0] + d[0], c = p[1] + d[1];
                if (r < 0 || c < 0 || r >= n || c >= n || dist[r][c] != -1) continue;
                dist[r][c] = dist[p[0]][p[1]] + 1;
                best = std::max(best, dist[r][c]);
                queue.push({r, c});
            }
        }
        return best;
    }
};
