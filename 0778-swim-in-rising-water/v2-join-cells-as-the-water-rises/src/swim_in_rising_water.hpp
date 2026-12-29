#pragma once

#include <iterator>
#include <vector>

class SwimInRisingWater {
public:
    int swimInWater(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        std::vector<int> cellAt(n * n);
        std::vector<int> parent(n * n);
        for (int i = 0; i < n * n; ++i) {
            cellAt[grid[i / n][i % n]] = i;
            parent[i] = i;
        }
        for (int time = 0; time < n * n; ++time) {
            int r = cellAt[time] / n, c = cellAt[time] % n;
            for (const std::vector<int>& d : std::vector<std::vector<int>>{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int a = r + d[0], b = c + d[1];
                if (a < 0 || b < 0 || a == n || b == n || grid[a][b] > time) continue;
                parent[find(parent, a * n + b)] = find(parent, r * n + c);
            }
            if (find(parent, 0) == find(parent, n * n - 1)) return time;
        }
        return -1;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
