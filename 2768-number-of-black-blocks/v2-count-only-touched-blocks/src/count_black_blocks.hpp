#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class CountBlackBlocks {
public:
    std::vector<long long> countBlackBlocks(int m, int n, const std::vector<std::vector<int>>& coordinates) {
        MyHashMap<long long, int> black;
        for (const std::vector<int>& c : coordinates)
            for (int x = std::max(0, c[0] - 1); x <= std::min(c[0], m - 2); ++x)
                for (int y = std::max(0, c[1] - 1); y <= std::min(c[1], n - 2); ++y)
                    ++black[static_cast<long long>(x) * n + y];
        std::vector<long long> blocks(5);
        blocks[0] = (m - 1LL) * (n - 1) - std::ssize(black);
        for (int count : black.values()) ++blocks[count];
        return blocks;
    }
};
