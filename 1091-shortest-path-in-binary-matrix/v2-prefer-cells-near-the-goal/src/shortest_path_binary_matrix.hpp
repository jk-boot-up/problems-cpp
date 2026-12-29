#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class ShortestPathBinaryMatrix {
public:
    int shortestPathBinaryMatrix(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;
        std::vector<std::vector<int>> length(n, std::vector<int>(n));
        length[0][0] = 1;
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        heap.push({n, 0, 0, 1});
        while (!heap.empty()) {
            std::vector<int> top = heap.top();
            heap.pop();
            int r = top[1], c = top[2], steps = top[3];
            if (r == n - 1 && c == n - 1) return steps;
            if (steps > length[r][c]) continue;
            for (int a = std::max(0, r - 1); a <= std::min(n - 1, r + 1); ++a) {
                for (int b = std::max(0, c - 1); b <= std::min(n - 1, c + 1); ++b) {
                    if (grid[a][b] == 1 || (length[a][b] > 0 && length[a][b] <= steps + 1)) continue;
                    length[a][b] = steps + 1;
                    heap.push({steps + 1 + std::max(n - 1 - a, n - 1 - b), a, b, steps + 1});
                }
            }
        }
        return -1;
    }
};
