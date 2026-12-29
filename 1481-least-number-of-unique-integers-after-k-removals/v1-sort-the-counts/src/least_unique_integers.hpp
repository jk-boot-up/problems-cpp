#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class LeastUniqueIntegers {
public:
    int findLeastNumOfUniqueInts(const std::vector<int>& arr, int k) {
        MyHashMap<int, int> count;
        for (int x : arr) ++count[x];
        std::vector<int> counts;
        for (int f : count.values()) counts.push_back(f);
        std::sort(counts.begin(), counts.end());
        int gone = 0;
        while (gone < std::ssize(counts) && counts[gone] <= k) k -= counts[gone++];
        return std::ssize(counts) - gone;
    }
};
