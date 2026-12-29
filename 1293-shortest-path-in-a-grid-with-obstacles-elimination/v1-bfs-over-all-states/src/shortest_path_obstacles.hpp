#pragma once

#include <iterator>
#include <queue>
#include <utility>
#include <vector>

class ShortestPathObstacles {
public:
    int shortestPath(const std::vector<std::vector<int>>& grid, int k) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<std::vector<bool>>> seen(m,
                                                         std::vector<std::vector<bool>>(n, std::vector<bool>(k + 1)));
        std::queue<std::vector<int>> queue;
        queue.push({0, 0, 0, 0});
        seen[0][0][0] = true;
        std::vector<int> d = {0, 1, 0, -1, 0};
        while (!queue.empty()) {
            std::vector<int> s = std::move(queue.front());
            queue.pop();
            if (s[0] == m - 1 && s[1] == n - 1) return s[3];
            for (int i = 0; i < 4; ++i) {
                int r = s[0] + d[i], c = s[1] + d[i + 1];
                if (r < 0 || c < 0 || r == m || c == n) continue;
                int used = s[2] + grid[r][c];
                if (used > k || seen[r][c][used]) continue;
                seen[r][c][used] = true;
                queue.push({r, c, used, s[3] + 1});
            }
        }
        return -1;
    }
};
