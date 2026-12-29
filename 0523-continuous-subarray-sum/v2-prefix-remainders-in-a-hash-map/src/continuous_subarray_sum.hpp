#pragma once

#include <iterator>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class ContinuousSubarraySum {
public:
    bool checkSubarraySum(const std::vector<int>& nums, int k) {
        MyHashMap<long long, int> first;
        first[0LL] = -1;
        long long mod = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            mod = (mod + nums[i]) % k;
            std::optional<int> j = first.get(mod);
            if (!j.has_value()) first[mod] = i;
            else if (i - (*j) >= 2) return true;
        }
        return false;
    }
};
