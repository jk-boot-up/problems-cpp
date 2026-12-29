#pragma once

#include <stdexcept>
#include <vector>

#include "my_hash_set.hpp"

class FindDuplicate {
public:
    int findDuplicate(const std::vector<int>& nums) {
        MyHashSet<int> seen;
        for (int x : nums) {
            if (!seen.insert(x)) return x;
        }
        throw std::invalid_argument("No duplicate");
    }
};
