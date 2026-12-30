#pragma once

#include <cstdlib>
#include <iterator>
#include <numeric>
#include <stack>
#include <vector>

class PathWithMinimumEffort {
public:
    int minimumEffortPath(const std::vector<std::vector<int>>& heights) {
        int low = 0, high = 1'000'000;
        while (low < high) {
            int limit = std::midpoint(low, high);
            if (reaches(heights, limit)) high = limit;
            else low = limit + 1;
        }
        return low;
    }

private:
    bool reaches(const std::vector<std::vector<int>>& h, int limit) {
        int m = std::ssize(h), n = std::ssize(h[0]);
        std::vector<bool> seen(m * n);
        std::stack<int> stack;
        stack.push(0);
        seen[0] = true;
        while (!stack.empty()) {
            int cell = stack.top();
            stack.pop();
            for (const std::vector<int>& d : std::vector<std::vector<int>>{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int r = cell / n + d[0], c = cell % n + d[1];
                if (r < 0 || c < 0 || r == m || c == n || seen[r * n + c]) continue;
                if (std::abs(h[r][c] - h[cell / n][cell % n]) > limit) continue;
                seen[r * n + c] = true;
                stack.push(r * n + c);
            }
        }
        return seen[m * n - 1];
    }
};
