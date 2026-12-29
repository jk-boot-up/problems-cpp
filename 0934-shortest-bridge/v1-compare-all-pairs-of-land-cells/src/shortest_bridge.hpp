#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>
#include <iterator>
#include <vector>

class ShortestBridge {
public:
    int shortestBridge(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        std::vector<std::vector<int>> g(n);
        for (int i = 0; i < n; ++i) g[i] = grid[i];
        std::vector<std::vector<std::vector<int>>> islands;
        for (int r = 0; r < n; ++r) {
            for (int c = 0; c < n; ++c) {
                if (g[r][c] == 1) {
                    islands.emplace_back();
                    fill(g, r, c, islands.back());
                }
            }
        }
        int best = INT_MAX;
        for (const std::vector<int>& a : islands[0])
            for (const std::vector<int>& b : islands[1])
                best = std::min(best, std::abs(a[0] - b[0]) + std::abs(a[1] - b[1]) - 1);
        return best;
    }

private:
    void fill(std::vector<std::vector<int>>& g, int r, int c, std::vector<std::vector<int>>& cells) {
        if (r < 0 || c < 0 || r == std::ssize(g) || c == std::ssize(g) || g[r][c] != 1) return;
        g[r][c] = 2;
        cells.push_back({r, c});
        fill(g, r + 1, c, cells);
        fill(g, r - 1, c, cells);
        fill(g, r, c + 1, cells);
        fill(g, r, c - 1, cells);
    }
};
