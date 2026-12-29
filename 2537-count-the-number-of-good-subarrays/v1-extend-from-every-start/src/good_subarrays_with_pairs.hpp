#pragma once

#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class GoodSubarraysWithPairs {
public:
    long long countGood(const std::vector<int>& nums, int k) {
        long long good = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            MyHashMap<int, int> count;
            long long pairs = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                pairs += (++count[nums[j]]) - 1;
                if (pairs < k) continue;
                good += std::ssize(nums) - j;
                break;
            }
        }
        return good;
    }
};
