#pragma once

#include <algorithm>
#include <iterator>
#include <stack>
#include <utility>
#include <vector>

class MaxAreaOfIsland {
public:
    int maxAreaOfIsland(std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), best = 0;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (grid[r][c] != 1) continue;
                int area = 0;
                std::stack<std::vector<int>> stack;
                stack.push({r, c});
                grid[r][c] = 0;
                while (!stack.empty()) {
                    std::vector<int> cell = std::move(stack.top());
                    stack.pop();
                    ++area;
                    for (const std::vector<int>& d : dirs) {
                        int a = cell[0] + d[0], b = cell[1] + d[1];
                        if (a >= 0 && a < m && b >= 0 && b < n && grid[a][b] == 1) {
                            grid[a][b] = 0;
                            stack.push({a, b});
                        }
                    }
                }
                best = std::max(best, area);
            }
        }
        return best;
    }
};
