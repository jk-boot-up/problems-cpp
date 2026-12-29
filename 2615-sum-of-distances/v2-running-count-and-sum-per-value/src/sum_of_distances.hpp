#pragma once

#include <cstdlib>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class SumOfDistances {
    struct Seen {
        long long count = 0;
        long long indexSum = 0;
    };

public:
    std::vector<long long> distance(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<long long> out(n);
        for (int side = 0; side < 2; ++side) {
            MyHashMap<int, Seen> seen;
            for (int k = 0; k < n; ++k) {
                int i = side == 0 ? k : n - 1 - k;
                Seen& s = seen[nums[i]];
                out[i] += std::abs(s.count * i - s.indexSum);
                ++s.count;
                s.indexSum += i;
            }
        }
        return out;
    }
};
