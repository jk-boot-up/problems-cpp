#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class DungeonGame {
public:
    int calculateMinimumHP(const std::vector<std::vector<int>>& dungeon) {
        int n = std::ssize(dungeon[0]);
        std::vector<int> need(n + 1, INT_MAX);
        need[n - 1] = 1;
        for (int r = std::ssize(dungeon) - 1; r >= 0; --r)
            for (int c = n - 1; c >= 0; --c) need[c] = std::max(1, std::min(need[c], need[c + 1]) - dungeon[r][c]);
        return need[0];
    }
};
