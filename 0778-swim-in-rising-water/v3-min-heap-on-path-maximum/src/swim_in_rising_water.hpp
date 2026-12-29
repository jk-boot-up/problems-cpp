#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class SwimInRisingWater {
public:
    int swimInWater(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        std::vector<std::vector<bool>> seen(n, std::vector<bool>(n));
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        heap.push({grid[0][0], 0, 0});
        seen[0][0] = true;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (true) {
            std::vector<int> cur = heap.top();
            heap.pop();
            if (cur[1] == n - 1 && cur[2] == n - 1) return cur[0];
            for (const std::vector<int>& d : dirs) {
                int r = cur[1] + d[0], c = cur[2] + d[1];
                if (r >= 0 && r < n && c >= 0 && c < n && !seen[r][c]) {
                    seen[r][c] = true;
                    heap.push({std::max(cur[0], grid[r][c]), r, c});
                }
            }
        }
    }
};
