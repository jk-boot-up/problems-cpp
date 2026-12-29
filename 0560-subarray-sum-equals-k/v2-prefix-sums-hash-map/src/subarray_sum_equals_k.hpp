#pragma once

#include <vector>

#include "my_hash_map.hpp"

class SubarraySumEqualsK {
public:
    int subarraySum(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> seen;
        seen[0] = 1;
        int sum = 0, count = 0;
        for (int x : nums) {
            sum += x;
            count += seen.getOrDefault(sum - k, 0);
            ++seen[sum];
        }
        return count;
    }
};
