#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class GridQueries {
public:
    std::vector<int> maxPoints(const std::vector<std::vector<int>>& grid, const std::vector<int>& queries) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), points = 0;
        std::vector<int> order(queries.size());
        for (int i = 0; i < std::ssize(order); ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return queries[a] < queries[b]; });
        std::vector<int> out(queries.size());
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        auto borderOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(borderOrder)> border(borderOrder);
        border.push({grid[0][0], 0, 0});
        seen[0][0] = true;
        for (int q : order) {
            while (!border.empty() && border.top()[0] < queries[q]) {
                std::vector<int> cell = border.top();
                border.pop();
                ++points;
                for (int d = 0; d < 4; ++d) {
                    int r = cell[1] + (d - 1) % 2, c = cell[2] + (d - 2) % 2;
                    if (r < 0 || c < 0 || r == m || c == n || seen[r][c]) continue;
                    seen[r][c] = true;
                    border.push({grid[r][c], r, c});
                }
            }
            out[q] = points;
        }
        return out;
    }
};
