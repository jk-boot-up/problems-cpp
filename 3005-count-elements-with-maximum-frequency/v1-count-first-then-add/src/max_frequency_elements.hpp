#pragma once

#include <algorithm>
#include <vector>

#include "my_hash_map.hpp"

class MaxFrequencyElements {
public:
    int maxFrequencyElements(const std::vector<int>& nums) {
        MyHashMap<int, int> count;
        for (int x : nums) ++count[x];
        int most = 0, total = 0;
        for (int c : count.values()) most = std::max(most, c);
        for (int c : count.values())
            if (c == most) total += c;
        return total;
    }
};
