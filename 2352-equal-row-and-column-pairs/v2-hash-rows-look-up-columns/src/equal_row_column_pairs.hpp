#pragma once

#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class EqualRowColumnPairs {
public:
    int equalPairs(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid), pairs = 0;
        MyHashMap<std::vector<int>, int> rows;
        for (const std::vector<int>& row : grid) {
            ++rows[row];
        }
        for (int c = 0; c < n; ++c) {
            std::vector<int> key;
            for (int r = 0; r < n; ++r) key.push_back(grid[r][c]);
            pairs += rows.getOrDefault(key, 0);
        }
        return pairs;
    }
};
