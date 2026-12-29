#pragma once

#include <vector>

#include "my_hash_set.hpp"

class MaximumXor {
public:
    int findMaximumXOR(const std::vector<int>& nums) {
        int best = 0;
        for (int b = 30; b >= 0; --b) {
            int candidate = (best >> b) | 1;  // best has zeros from bit b on
            MyHashSet<int> prefixes;
            for (int x : nums) {
                prefixes.insert(x >> b);
                if (!prefixes.contains((x >> b) ^ candidate)) continue;
                best |= 1 << b;
                break;
            }
        }
        return best;
    }
};
