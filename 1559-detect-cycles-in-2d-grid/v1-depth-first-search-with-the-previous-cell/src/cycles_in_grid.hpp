#pragma once

#include <iterator>
#include <stack>
#include <string>
#include <utility>
#include <vector>

class CyclesInGrid {
public:
    bool containsCycle(const std::vector<std::string>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<bool> seen(m * n);
        std::vector<std::vector<int>> directions = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};
        for (int start = 0; start < m * n; ++start) {
            if (seen[start]) continue;
            seen[start] = true;
            std::stack<std::vector<int>> stack;
            stack.push({start, -1});
            while (!stack.empty()) {
                std::vector<int> s = std::move(stack.top());
                stack.pop();
                int r = s[0] / n, c = s[0] % n;
                for (const std::vector<int>& d : directions) {
                    int x = r + d[0], y = c + d[1], to = x * n + y;
                    if (x < 0 || y < 0 || x == m || y == n || grid[x][y] != grid[r][c] || to == s[1]) continue;
                    if (seen[to]) return true;
                    seen[to] = true;
                    stack.push({to, s[0]});
                }
            }
        }
        return false;
    }
};
