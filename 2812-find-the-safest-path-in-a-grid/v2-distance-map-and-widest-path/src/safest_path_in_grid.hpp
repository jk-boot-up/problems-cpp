#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <utility>
#include <vector>

class SafestPathInGrid {
public:
    int maximumSafenessFactor(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        std::vector<int> d = {0, 1, 0, -1, 0};
        std::vector<std::vector<int>> far(n, std::vector<int>(n));
        std::queue<std::vector<int>> queue;
        for (int r = 0; r < n; ++r) {
            for (int c = 0; c < n; ++c) {
                far[r][c] = grid[r][c] == 1 ? 0 : -1;
                if (far[r][c] == 0) queue.push({r, c});
            }
        }
        while (!queue.empty()) {
            std::vector<int> q = std::move(queue.front());
            queue.pop();
            for (int i = 0; i < 4; ++i) {
                int r = q[0] + d[i], c = q[1] + d[i + 1];
                if (r < 0 || c < 0 || r == n || c == n || far[r][c] >= 0) continue;
                far[r][c] = far[q[0]][q[1]] + 1;
                queue.push({r, c});
            }
        }
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return b[2] > a[2]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        std::vector<std::vector<bool>> seen(n, std::vector<bool>(n));
        heap.push({0, 0, far[0][0]});
        seen[0][0] = true;
        while (true) {
            std::vector<int> q = heap.top();
            heap.pop();
            if (q[0] == n - 1 && q[1] == n - 1) return q[2];
            for (int i = 0; i < 4; ++i) {
                int r = q[0] + d[i], c = q[1] + d[i + 1];
                if (r < 0 || c < 0 || r == n || c == n || seen[r][c]) continue;
                seen[r][c] = true;
                heap.push({r, c, std::min(q[2], far[r][c])});
            }
        }
    }
};
