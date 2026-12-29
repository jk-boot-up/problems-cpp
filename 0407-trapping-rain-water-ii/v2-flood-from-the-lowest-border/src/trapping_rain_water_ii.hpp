#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class TrappingRainWaterII {
public:
    int trapRainWater(const std::vector<std::vector<int>>& heightMap) {
        int m = std::ssize(heightMap), n = std::ssize(heightMap[0]), water = 0;
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        auto wallOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[2] > b[2]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(wallOrder)> wall(wallOrder);
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (r > 0 && c > 0 && r < m - 1 && c < n - 1) continue;
                seen[r][c] = true;
                wall.push({r, c, heightMap[r][c]});
            }
        }
        std::vector<int> d = {0, 1, 0, -1, 0};
        while (!wall.empty()) {
            std::vector<int> w = wall.top();
            wall.pop();
            for (int i = 0; i < 4; ++i) {
                int r = w[0] + d[i], c = w[1] + d[i + 1];
                if (r < 0 || c < 0 || r == m || c == n || seen[r][c]) continue;
                seen[r][c] = true;
                water += std::max(0, w[2] - heightMap[r][c]);
                wall.push({r, c, std::max(w[2], heightMap[r][c])});
            }
        }
        return water;
    }
};
