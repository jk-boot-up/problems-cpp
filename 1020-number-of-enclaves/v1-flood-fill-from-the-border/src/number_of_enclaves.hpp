#pragma once

#include <iterator>
#include <stack>
#include <utility>
#include <vector>

class NumberOfEnclaves {
public:
    int numEnclaves(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        std::stack<std::vector<int>> stack;
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c)
                if ((r == 0 || c == 0 || r == m - 1 || c == n - 1) && grid[r][c] == 1) {
                    seen[r][c] = true;
                    stack.push({r, c});
                }
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!stack.empty()) {
            std::vector<int> p = std::move(stack.top());
            stack.pop();
            for (const std::vector<int>& d : dirs) {
                int r = p[0] + d[0], c = p[1] + d[1];
                if (r >= 0 && c >= 0 && r < m && c < n && grid[r][c] == 1 && !seen[r][c]) {
                    seen[r][c] = true;
                    stack.push({r, c});
                }
            }
        }
        int count = 0;
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c)
                if (grid[r][c] == 1 && !seen[r][c]) ++count;
        return count;
    }
};
