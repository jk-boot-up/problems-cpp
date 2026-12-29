#pragma once

#include <iterator>
#include <stack>
#include <utility>
#include <vector>

class NumberOfClosedIslands {
public:
    int closedIsland(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<int>> g(m);
        for (int r = 0; r < m; ++r) g[r] = grid[r];
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c)
                if ((r == 0 || c == 0 || r == m - 1 || c == n - 1) && g[r][c] == 0) sink(g, r, c);
        int count = 0;
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c)
                if (g[r][c] == 0) {
                    ++count;
                    sink(g, r, c);
                }
        return count;
    }

private:
    void sink(std::vector<std::vector<int>>& g, int r0, int c0) {
        std::stack<std::vector<int>> stack;
        g[r0][c0] = 1;
        stack.push({r0, c0});
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!stack.empty()) {
            std::vector<int> p = std::move(stack.top());
            stack.pop();
            for (const std::vector<int>& d : dirs) {
                int r = p[0] + d[0], c = p[1] + d[1];
                if (r >= 0 && c >= 0 && r < std::ssize(g) && c < std::ssize(g[0]) && g[r][c] == 0) {
                    g[r][c] = 1;
                    stack.push({r, c});
                }
            }
        }
    }
};
