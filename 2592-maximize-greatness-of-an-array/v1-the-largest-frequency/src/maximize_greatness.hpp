#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class MaximizeGreatness {
public:
    int maximizeGreatness(const std::vector<int>& nums) {
        MyHashMap<int, int> count;
        int most = 0;
        for (int x : nums) most = std::max(most, ++count[x]);
        return std::ssize(nums) - most;
    }
};
