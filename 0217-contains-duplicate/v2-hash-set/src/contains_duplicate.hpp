#pragma once

#include <vector>

#include "my_hash_set.hpp"

class ContainsDuplicate {
public:
    bool containsDuplicate(const std::vector<int>& nums) {
        MyHashSet<int> seen;
        for (int x : nums) {
            if (!seen.insert(x)) return true;
        }
        return false;
    }
};
