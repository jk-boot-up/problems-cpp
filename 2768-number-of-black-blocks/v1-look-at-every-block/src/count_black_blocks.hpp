#pragma once

#include <vector>

#include "my_hash_set.hpp"

class CountBlackBlocks {
public:
    std::vector<long long> countBlackBlocks(int m, int n, const std::vector<std::vector<int>>& coordinates) {
        MyHashSet<long long> black;
        for (const std::vector<int>& c : coordinates) black.insert(static_cast<long long>(c[0]) * n + c[1]);
        std::vector<long long> blocks(5);
        for (int x = 0; x < m - 1; ++x) {
            for (int y = 0; y < n - 1; ++y) {
                int count = 0;
                for (int k = 0; k < 4; ++k)
                    if (black.contains(static_cast<long long>(x + k / 2) * n + y + k % 2)) ++count;
                ++blocks[count];
            }
        }
        return blocks;
    }
};
