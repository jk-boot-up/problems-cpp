#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class FruitIntoBaskets {
public:
    int totalFruit(const std::vector<int>& fruits) {
        MyHashMap<int, int> count;
        int left = 0, best = 0;
        for (int right = 0; right < std::ssize(fruits); ++right) {
            ++count[fruits[right]];
            while (std::ssize(count) > 2) {
                int f = fruits[left++];
                if ((--count[f]) == 0) count.erase(f);
            }
            best = std::max(best, right - left + 1);
        }
        return best;
    }
};
