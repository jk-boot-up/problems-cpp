#pragma once

#include <algorithm>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class GoodSubarraySum {
public:
    long long maximumSubarraySum(const std::vector<int>& nums, int k) {
        MyHashMap<int, long long> before;  // first value -> smallest prefix sum in front of it
        long long sum = 0;
        std::optional<long long> best;
        for (int x : nums) {
            if (!before.putIfAbsent(x, sum)) before[x] = std::min(before[x], sum);
            sum += x;
            for (int first : {x - k, x + k}) {
                const long long* prefix = before.find(first);
                if (prefix != nullptr) best = std::max(best, std::optional(sum - *prefix));
            }
        }
        return best.value_or(0);
    }
};
