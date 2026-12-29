#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MakingALargeIsland {
public:
    int largestIsland(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid), best = 0;
        std::vector<std::vector<int>> g(n);
        for (int i = 0; i < n; ++i) g[i] = grid[i];
        std::vector<int> size = {0, 0};  // ids start at 2
        for (int r = 0; r < n; ++r) {
            for (int c = 0; c < n; ++c) {
                if (g[r][c] == 1) {
                    size.push_back(fill(g, r, c, static_cast<int>(size.size())));
                    best = std::max(best, size.back());
                }
            }
        }
        std::vector<int> d = {0, 1, 0, -1, 0};
        for (int r = 0; r < n; ++r) {
            for (int c = 0; c < n; ++c) {
                if (g[r][c] != 0) continue;
                int total = 1;
                std::vector<int> ids(4);
                for (int k = 0; k < 4; ++k) {
                    int a = r + d[k], b = c + d[k + 1];
                    int id = a < 0 || b < 0 || a == n || b == n ? 0 : g[a][b];
                    bool counted = false;
                    for (int j = 0; j < k; ++j) counted |= ids[j] == id;
                    ids[k] = id;
                    if (!counted) total += size[id];
                }
                best = std::max(best, total);
            }
        }
        return best;
    }

private:
    int fill(std::vector<std::vector<int>>& g, int r, int c, int id) {
        if (r < 0 || c < 0 || r == std::ssize(g) || c == std::ssize(g) || g[r][c] != 1) return 0;
        g[r][c] = id;
        return 1 + fill(g, r + 1, c, id) + fill(g, r - 1, c, id) + fill(g, r, c + 1, id) + fill(g, r, c - 1, id);
    }
};
