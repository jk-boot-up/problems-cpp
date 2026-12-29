#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class MaxAreaOfIsland {
public:
    int maxAreaOfIsland(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), best = 0;
        std::vector<bool> seen(m * n);
        for (int start = 0; start < m * n; ++start) {
            if (grid[start / n][start % n] == 0 || seen[start]) continue;
            seen[start] = true;
            std::queue<int> queue;
            queue.push(start);
            int area = 0;
            while (!queue.empty()) {
                int cell = queue.front();
                queue.pop();
                ++area;
                for (const std::vector<int>& d : std::vector<std::vector<int>>{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                    int r = cell / n + d[0], c = cell % n + d[1];
                    if (r < 0 || c < 0 || r == m || c == n || grid[r][c] == 0 || seen[r * n + c]) continue;
                    seen[r * n + c] = true;
                    queue.push(r * n + c);
                }
            }
            best = std::max(best, area);
        }
        return best;
    }
};
