#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class TrappingRainWaterII {
public:
    int trapRainWater(const std::vector<std::vector<int>>& heightMap) {
        int m = std::ssize(heightMap), n = std::ssize(heightMap[0]), water = 0;
        std::vector<std::vector<int>> level(m, std::vector<int>(n));
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c)
                level[r][c] = r == 0 || c == 0 || r == m - 1 || c == n - 1 ? heightMap[r][c] : INT_MAX;
        for (bool changed = true; changed;) {
            changed = false;
            for (int r = 1; r < m - 1; ++r) {
                for (int c = 1; c < n - 1; ++c) {
                    int low = std::min(std::min(level[r - 1][c], level[r + 1][c]),
                                       std::min(level[r][c - 1], level[r][c + 1]));
                    int next = std::max(heightMap[r][c], low);
                    if (next < level[r][c]) {
                        level[r][c] = next;
                        changed = true;
                    }
                }
            }
        }
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c) water += level[r][c] - heightMap[r][c];
        return water;
    }
};
