#pragma once

#include <vector>

#include "my_hash_map.hpp"

class GoodSubarraysWithPairs {
public:
    long long countGood(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> count;
        long long pairs = 0, good = 0;
        int from = 0;
        for (int x : nums) {
            pairs += (++count[x]) - 1;
            while (pairs >= k) pairs -= --count[nums[from++]];
            good += from;
        }
        return good;
    }
};
