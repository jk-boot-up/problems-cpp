#pragma once

#include <algorithm>
#include <iterator>
#include <stack>
#include <vector>

class SwimInRisingWater {
public:
    int swimInWater(const std::vector<std::vector<int>>& grid) {
        int time = std::max(grid[0][0], grid.back()[std::ssize(grid) - 1]);
        while (!reaches(grid, time)) ++time;
        return time;
    }

private:
    bool reaches(const std::vector<std::vector<int>>& grid, int time) {
        int n = std::ssize(grid);
        std::vector<bool> seen(n * n);
        std::stack<int> stack;
        stack.push(0);
        seen[0] = true;
        while (!stack.empty()) {
            int cell = stack.top();
            stack.pop();
            if (cell == n * n - 1) return true;
            for (const std::vector<int>& d : std::vector<std::vector<int>>{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int r = cell / n + d[0], c = cell % n + d[1];
                if (r < 0 || c < 0 || r == n || c == n || grid[r][c] > time || seen[r * n + c]) continue;
                seen[r * n + c] = true;
                stack.push(r * n + c);
            }
        }
        return false;
    }
};
