#pragma once

#include <vector>

#include "my_hash_map.hpp"

class GoodMeals {
public:
    int countPairs(const std::vector<int>& deliciousness) {
        MyHashMap<int, int> seen;
        long long meals = 0;
        for (int x : deliciousness) {
            for (int power = 1; power <= 1 << 21; power *= 2) meals += seen.getOrDefault(power - x, 0);
            ++seen[x];
        }
        return static_cast<int>(meals % 1'000'000'007);
    }
};
