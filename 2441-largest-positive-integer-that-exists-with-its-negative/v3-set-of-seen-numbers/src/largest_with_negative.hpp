#pragma once

#include <algorithm>
#include <cstdlib>
#include <vector>

#include "my_hash_set.hpp"

class LargestWithNegative {
public:
    int findMaxK(const std::vector<int>& nums) {
        MyHashSet<int> seen;
        int best = -1;
        for (int x : nums) {
            if (seen.contains(-x)) best = std::max(best, std::abs(x));
            seen.insert(x);
        }
        return best;
    }
};
