#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class RankTransform {
public:
    std::vector<int> arrayRankTransform(const std::vector<int>& arr) {
        std::vector<int> sorted = arr;
        std::sort(sorted.begin(), sorted.end());
        MyHashMap<int, int> rank;
        for (int x : sorted)
            if (!rank.contains(x)) rank[x] = static_cast<int>(rank.size()) + 1;
        std::vector<int> out(arr.size());
        for (int i = 0; i < std::ssize(arr); ++i) out[i] = rank.at(arr[i]);
        return out;
    }
};
