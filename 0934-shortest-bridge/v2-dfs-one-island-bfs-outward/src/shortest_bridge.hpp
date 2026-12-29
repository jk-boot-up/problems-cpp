#pragma once

#include <deque>
#include <iterator>
#include <utility>
#include <vector>

class ShortestBridge {
    inline static const std::vector<int> D = {0, 1, 0, -1, 0};

public:
    int shortestBridge(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        std::vector<std::vector<int>> g(n);
        for (int i = 0; i < n; ++i) g[i] = grid[i];
        std::deque<std::vector<int>> queue;
        for (int i = 0; i < n * n && queue.empty(); ++i)
            if (g[i / n][i % n] == 1) fill(g, i / n, i % n, queue);
        for (int flips = 0;; ++flips) {
            for (int k = std::ssize(queue); k > 0; --k) {
                std::vector<int> c = std::move(queue.front());
                queue.pop_front();
                for (int d = 0; d < 4; ++d) {
                    int r = c[0] + D[d], q = c[1] + D[d + 1];
                    if (r < 0 || q < 0 || r == n || q == n || g[r][q] == 2) continue;
                    if (g[r][q] == 1) return flips;
                    g[r][q] = 2;
                    queue.push_back({r, q});
                }
            }
        }
    }

private:
    void fill(std::vector<std::vector<int>>& g, int r, int c, std::deque<std::vector<int>>& queue) {
        if (r < 0 || c < 0 || r == std::ssize(g) || c == std::ssize(g) || g[r][c] != 1) return;
        g[r][c] = 2;
        queue.push_back({r, c});
        for (int d = 0; d < 4; ++d) fill(g, r + D[d], c + D[d + 1], queue);
    }
};
