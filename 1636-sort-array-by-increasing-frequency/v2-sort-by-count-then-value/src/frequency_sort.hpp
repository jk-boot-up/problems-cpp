#pragma once

#include <algorithm>
#include <vector>

#include "my_hash_map.hpp"

class FrequencySort {
public:
    std::vector<int> frequencySort(const std::vector<int>& nums) {
        MyHashMap<int, int> count;
        for (int x : nums) ++count[x];
        std::vector<int> out = nums;
        std::sort(out.begin(), out.end(), [&](int a, int b) {
            int ca = count.at(a), cb = count.at(b);
            return ca != cb ? ca < cb : a > b;
        });
        return out;
    }
};
