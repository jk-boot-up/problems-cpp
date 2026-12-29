#pragma once

#include <iterator>
#include <queue>
#include <vector>

class MinCostValidPath {
public:
    int minCost(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<int>> move = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        std::vector<std::vector<bool>> done(m, std::vector<bool>(n));
        auto queueOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(queueOrder)> queue(queueOrder);
        queue.push({0, 0, 0});
        while (true) {
            std::vector<int> p = queue.top();
            queue.pop();
            int r = p[1], c = p[2];
            if (r == m - 1 && c == n - 1) return p[0];
            if (done[r][c]) continue;
            done[r][c] = true;
            for (int d = 0; d < 4; ++d) {
                int x = r + move[d][0], y = c + move[d][1];
                if (x >= 0 && y >= 0 && x < m && y < n && !done[x][y])
                    queue.push({p[0] + (grid[r][c] == d + 1 ? 0 : 1), x, y});
            }
        }
    }
};
