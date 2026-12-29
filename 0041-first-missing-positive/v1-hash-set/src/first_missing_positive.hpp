#pragma once

#include <vector>

#include "my_hash_set.hpp"

class FirstMissingPositive {
public:
    int firstMissingPositive(const std::vector<int>& nums) {
        MyHashSet<int> present;
        for (int x : nums) present.insert(x);
        int candidate = 1;
        while (present.contains(candidate)) ++candidate;
        return candidate;
    }
};
