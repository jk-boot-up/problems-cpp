#pragma once

#include <vector>

#include "my_hash_set.hpp"

class SingleNumber {
public:
    int singleNumber(const std::vector<int>& nums) {
        MyHashSet<int> seen;
        for (int v : nums) {
            if (!seen.insert(v)) seen.erase(v);
        }
        return *seen.begin();
    }
};
