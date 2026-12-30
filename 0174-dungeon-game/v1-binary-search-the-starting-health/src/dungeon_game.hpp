#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class DungeonGame {
public:
    int calculateMinimumHP(const std::vector<std::vector<int>>& dungeon) {
        int lo = 1, hi = 1000 * (std::ssize(dungeon) + std::ssize(dungeon[0])) + 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (survives(dungeon, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

private:
    bool survives(const std::vector<std::vector<int>>& d, int start) {
        int n = std::ssize(d[0]);
        std::vector<int> health(n);  // 0 means no living path
        for (int r = 0; r < std::ssize(d); ++r) {
            for (int c = 0; c < n; ++c) {
                int before = r == 0 && c == 0 ? start : std::max(health[c], c > 0 ? health[c - 1] : 0);
                health[c] = before > 0 ? std::max(0, before + d[r][c]) : 0;
            }
        }
        return health[n - 1] > 0;
    }
};
