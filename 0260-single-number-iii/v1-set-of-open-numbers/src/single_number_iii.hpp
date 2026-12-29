#pragma once

#include <vector>

#include "my_hash_set.hpp"

class SingleNumberIII {
public:
    std::vector<int> singleNumber(const std::vector<int>& nums) {
        MyHashSet<int> open;
        for (int x : nums)
            if (!open.insert(x)) open.erase(x);
        std::vector<int> out(2);
        int i = 0;
        for (int x : open) out[i++] = x;
        return out;
    }
};
