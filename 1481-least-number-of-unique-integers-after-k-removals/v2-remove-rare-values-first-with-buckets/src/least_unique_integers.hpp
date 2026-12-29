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
        std::vector<int> values(arr.size() + 1);  // values[f]: how many values occur f times
        for (int f : count.values()) ++values[f];
        int left = std::ssize(count);
        for (int f = 1; f <= k; ++f) {
            int gone = std::min(k / f, values[f]);
            left -= gone;
            k -= gone * f;
        }
        return left;
    }
};
