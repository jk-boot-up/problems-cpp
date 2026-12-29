#pragma once

#include <iterator>
#include <string>
#include <vector>

class CyclesInGrid {
public:
    bool containsCycle(const std::vector<std::string>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<int> parent(m * n);
        for (int i = 0; i < std::ssize(parent); ++i) parent[i] = i;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (c + 1 < n && grid[r][c] == grid[r][c + 1] && !union_(parent, r * n + c, r * n + c + 1)) return true;
                if (r + 1 < m && grid[r][c] == grid[r + 1][c] && !union_(parent, r * n + c, r * n + n + c)) return true;
            }
        }
        return false;
    }

private:
    bool union_(std::vector<int>& parent, int a, int b) {
        a = find(parent, a);
        b = find(parent, b);
        parent[a] = b;
        return a != b;
    }

    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
