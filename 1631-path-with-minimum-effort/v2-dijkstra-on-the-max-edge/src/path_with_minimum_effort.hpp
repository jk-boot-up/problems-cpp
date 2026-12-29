#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>
#include <iterator>
#include <queue>
#include <vector>

class PathWithMinimumEffort {
public:
    int minimumEffortPath(const std::vector<std::vector<int>>& heights) {
        int m = std::ssize(heights), n = std::ssize(heights[0]);
        std::vector<std::vector<int>> effort(m, std::vector<int>(n, INT_MAX));
        effort[0][0] = 0;
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        heap.push({0, 0, 0});
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!heap.empty()) {
            std::vector<int> top = heap.top();
            heap.pop();
            int e = top[0], r = top[1], c = top[2];
            if (e > effort[r][c]) continue;
            if (r == m - 1 && c == n - 1) return e;
            for (const std::vector<int>& d : dirs) {
                int nr = r + d[0], nc = c + d[1];
                if (nr < 0 || nc < 0 || nr >= m || nc >= n) continue;
                int ne = std::max(e, std::abs(heights[nr][nc] - heights[r][c]));
                if (ne < effort[nr][nc]) {
                    effort[nr][nc] = ne;
                    heap.push({ne, nr, nc});
                }
            }
        }
        return 0;
    }
};
