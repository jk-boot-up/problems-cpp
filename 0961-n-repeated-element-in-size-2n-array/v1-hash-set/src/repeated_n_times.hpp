#pragma once

#include <vector>

#include "my_hash_set.hpp"

class RepeatedNTimes {
public:
    int repeatedNTimes(const std::vector<int>& nums) {
        MyHashSet<int> seen;
        for (int x : nums) {
            if (seen.contains(x)) return x;
            seen.insert(x);
        }
        return -1;
    }
};
