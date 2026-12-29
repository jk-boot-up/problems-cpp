#pragma once

#include <vector>

#include "my_hash_map.hpp"

class RemoveDuplicatesII {
public:
    int removeDuplicates(std::vector<int>& nums) {
        MyHashMap<int, int> kept;
        int size = 0;
        for (int x : nums) {
            if (kept.getOrDefault(x, 0) == 2) continue;
            ++kept[x];
            nums[size++] = x;
        }
        return size;
    }
};
