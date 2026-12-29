#pragma once

#include <iterator>
#include <queue>
#include <utility>
#include <vector>

class GridQueries {
public:
    std::vector<int> maxPoints(const std::vector<std::vector<int>>& grid, const std::vector<int>& queries) {
        std::vector<int> out(queries.size());
        for (int q = 0; q < std::ssize(out); ++q) out[q] = reach(grid, queries[q]);
        return out;
    }

private:
    int reach(const std::vector<std::vector<int>>& grid, int limit) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), points = 0;
        if (grid[0][0] >= limit) return 0;
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        seen[0][0] = true;
        std::queue<std::vector<int>> queue;
        queue.push({0, 0});
        while (!queue.empty()) {
            std::vector<int> cell = std::move(queue.front());
            queue.pop();
            ++points;
            for (int d = 0; d < 4; ++d) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || seen[r][c] || grid[r][c] >= limit) continue;
                seen[r][c] = true;
                queue.push({r, c});
            }
        }
        return points;
    }
};
