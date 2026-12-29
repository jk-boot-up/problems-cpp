#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class AtMostKFrequency {
public:
    int maxSubarrayLength(const std::vector<int>& nums, int k) {
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            MyHashMap<int, int> count;
            int j = i;
            while (j < std::ssize(nums) && (++count[nums[j]]) <= k) ++j;
            best = std::max(best, j - i);
        }
        return best;
    }
};
