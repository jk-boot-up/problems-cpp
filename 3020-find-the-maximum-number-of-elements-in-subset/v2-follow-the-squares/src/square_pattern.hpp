#pragma once

#include <algorithm>
#include <vector>

#include "my_hash_map.hpp"

class SquarePattern {
public:
    int maximumLength(const std::vector<int>& nums) {
        MyHashMap<long long, int> count;
        for (int x : nums) ++count[static_cast<long long>(x)];
        int ones = count.getOrDefault(1LL, 0), best = ones % 2 == 1 ? ones : ones - 1;
        for (long long start : count.keys()) {
            if (start == 1) continue;
            int length = 0;
            long long x = start;
            for (; count.getOrDefault(x, 0) >= 2; x *= x) length += 2;
            best = std::max(best, count.contains(x) ? length + 1 : length - 1);
        }
        return best;
    }
};
