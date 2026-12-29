#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_set.hpp"

class MakeArrayContinuous {
public:
    int minOperations(const std::vector<int>& nums) {
        MyHashSet<int> values;
        for (int x : nums) values.insert(x);
        int keep = 0;
        for (int x : values) {
            int inside = 0;
            for (int y : values)
                if (y >= x && y - x < std::ssize(nums)) ++inside;
            keep = std::max(keep, inside);
        }
        return std::ssize(nums) - keep;
    }
};
