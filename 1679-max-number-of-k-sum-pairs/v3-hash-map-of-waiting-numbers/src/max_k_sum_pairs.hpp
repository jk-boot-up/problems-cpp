#pragma once

#include <vector>

#include "my_hash_map.hpp"

class MaxKSumPairs {
public:
    int maxOperations(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> waiting;
        int ops = 0;
        for (int x : nums) {
            int partner = waiting.getOrDefault(k - x, 0);
            if (partner > 0) {
                waiting[k - x] = partner - 1;
                ++ops;
            } else {
                ++waiting[x];
            }
        }
        return ops;
    }
};
