#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class BrickWall {
public:
    int leastBricks(const std::vector<std::vector<int>>& wall) {
        MyHashMap<int, int> edges;
        int most = 0;
        for (const std::vector<int>& row : wall) {
            int at = 0;
            for (int i = 0; i < std::ssize(row) - 1; ++i) {
                at += row[i];
                most = std::max(most, ++edges[at]);
            }
        }
        return std::ssize(wall) - most;
    }
};
