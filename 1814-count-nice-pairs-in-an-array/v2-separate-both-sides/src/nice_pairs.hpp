#pragma once

#include <vector>

#include "my_hash_map.hpp"

class NicePairs {
public:
    int countNicePairs(const std::vector<int>& nums) {
        MyHashMap<int, int> seen;
        long long pairs = 0;
        for (int x : nums) {
            int reversed = 0;
            for (int rest = x; rest > 0; rest /= 10) reversed = 10 * reversed + rest % 10;
            int before = seen.getOrDefault(x - reversed, 0);
            pairs += before;
            seen[x - reversed] = before + 1;
        }
        return static_cast<int>(pairs % 1'000'000'007);
    }
};
