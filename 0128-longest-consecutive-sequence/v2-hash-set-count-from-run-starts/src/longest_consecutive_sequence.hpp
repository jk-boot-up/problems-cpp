#pragma once

#include <algorithm>
#include <vector>

#include "my_hash_set.hpp"

class LongestConsecutiveSequence {
public:
    int longestConsecutive(const std::vector<int>& nums) {
        MyHashSet<int> set;
        for (int x : nums) set.insert(x);
        int best = 0;
        for (int x : set) {
            if (!set.contains(x - 1)) {
                int len = 1;
                while (set.contains(x + len)) ++len;
                best = std::max(best, len);
            }
        }
        return best;
    }
};
