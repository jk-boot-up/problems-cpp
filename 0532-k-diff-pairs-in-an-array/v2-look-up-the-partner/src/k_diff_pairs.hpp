#pragma once

#include <vector>

#include "my_hash_map.hpp"

class KDiffPairs {
public:
    int findPairs(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> count;
        for (int x : nums) ++count[x];
        int pairs = 0;
        for (int x : count.keys())
            if (k == 0 ? count.at(x) > 1 : count.contains(x + k)) ++pairs;
        return pairs;
    }
};
