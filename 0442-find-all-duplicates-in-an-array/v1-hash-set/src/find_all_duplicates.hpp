#pragma once

#include <vector>

#include "my_hash_set.hpp"

class FindAllDuplicates {
public:
    std::vector<int> findDuplicates(const std::vector<int>& nums) {
        MyHashSet<int> seen;
        std::vector<int> out;
        for (int x : nums)
            if (!seen.insert(x)) out.push_back(x);
        return out;
    }
};
