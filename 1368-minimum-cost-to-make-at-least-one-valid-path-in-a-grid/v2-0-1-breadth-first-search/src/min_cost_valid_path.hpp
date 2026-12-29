#pragma once

#include <climits>
#include <deque>
#include <iterator>
#include <utility>
#include <vector>

class MinCostValidPath {
public:
    int minCost(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        const int move[4][2] = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        std::vector<std::vector<int>> cost(m, std::vector<int>(n, INT_MAX));
        cost[0][0] = 0;
        std::deque<std::pair<int, int>> queue = {{0, 0}};
        while (!queue.empty()) {
            auto [row, col] = queue.front();
            queue.pop_front();
            for (int d = 0; d < 4; ++d) {
                int r = row + move[d][0], c = col + move[d][1];
                if (r < 0 || c < 0 || r == m || c == n) continue;
                int step = grid[row][col] == d + 1 ? 0 : 1, total = cost[row][col] + step;
                if (total >= cost[r][c]) continue;
                cost[r][c] = total;
                if (step == 0) queue.emplace_front(r, c);
                else queue.emplace_back(r, c);
            }
        }
        return cost[m - 1][n - 1];
    }
};
