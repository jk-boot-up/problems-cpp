#pragma once

#include <algorithm>
#include <iterator>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class PathWithMaximumGold {
    std::vector<std::vector<int>> number;
    MyHashMap<int, int> memo;

public:
    int getMaximumGold(const std::vector<std::vector<int>>& grid) {
        number = std::vector<std::vector<int>>(grid.size(), std::vector<int>(grid[0].size()));
        memo = {};
        int k = 0, best = 0;
        for (int r = 0; r < std::ssize(grid); ++r)
            for (int c = 0; c < std::ssize(grid[0]); ++c)
                if (grid[r][c] > 0) number[r][c] = k++;
        for (int r = 0; r < std::ssize(grid); ++r)
            for (int c = 0; c < std::ssize(grid[0]); ++c) best = std::max(best, collect(grid, r, c, 0));
        return best;
    }

private:
    int collect(const std::vector<std::vector<int>>& grid, int r, int c, int used) {
        if (r < 0 || c < 0 || r == std::ssize(grid) || c == std::ssize(grid[0]) || grid[r][c] == 0) return 0;
        int bit = 1 << number[r][c];
        if ((used & bit) != 0) return 0;
        int key = used * 32 + number[r][c];
        std::optional<int> known = memo.get(key);
        if (known.has_value()) return *known;
        int now = used | bit;
        int best = std::max(std::max(collect(grid, r + 1, c, now), collect(grid, r - 1, c, now)),
                            std::max(collect(grid, r, c + 1, now), collect(grid, r, c - 1, now)));
        memo[key] = grid[r][c] + best;
        return grid[r][c] + best;
    }
};
