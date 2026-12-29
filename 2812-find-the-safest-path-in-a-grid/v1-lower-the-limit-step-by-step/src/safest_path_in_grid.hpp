#pragma once

#include <algorithm>
#include <iterator>
#include <stack>
#include <utility>
#include <vector>

class SafestPathInGrid {
    std::vector<std::vector<int>> far;

public:
    int maximumSafenessFactor(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        far = std::vector<std::vector<int>>(n, std::vector<int>(n));
        for (int r = 0; r < n; ++r)
            for (int c = 0; c < n; ++c) far[r][c] = grid[r][c] == 1 ? 0 : 2 * n;
        for (int r = 0; r < n; ++r)
            for (int c = 0; c < n; ++c) {
                // distances from above and left, then from below and right
                if (r > 0) far[r][c] = std::min(far[r][c], far[r - 1][c] + 1);
                if (c > 0) far[r][c] = std::min(far[r][c], far[r][c - 1] + 1);
            }
        for (int r = n - 1; r >= 0; --r)
            for (int c = n - 1; c >= 0; --c) {
                if (r < n - 1) far[r][c] = std::min(far[r][c], far[r + 1][c] + 1);
                if (c < n - 1) far[r][c] = std::min(far[r][c], far[r][c + 1] + 1);
            }
        int limit = std::min(far[0][0], far[n - 1][n - 1]);
        while (!reaches(limit)) --limit;
        return limit;
    }

private:
    bool reaches(int limit) {
        int n = std::ssize(far);
        std::vector<std::vector<bool>> seen(n, std::vector<bool>(n));
        std::stack<std::vector<int>> stack;
        stack.push({0, 0});
        while (!stack.empty()) {
            std::vector<int> q = std::move(stack.top());
            stack.pop();
            int r = q[0], c = q[1];
            if (r < 0 || c < 0 || r == n || c == n || seen[r][c] || far[r][c] < limit) continue;
            if (r == n - 1 && c == n - 1) return true;
            seen[r][c] = true;
            stack.push({r - 1, c});
            stack.push({r, c - 1});
            stack.push({r + 1, c});
            stack.push({r, c + 1});
        }
        return false;
    }
};
