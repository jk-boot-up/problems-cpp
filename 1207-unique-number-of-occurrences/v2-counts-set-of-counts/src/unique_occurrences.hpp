#pragma once

#include <vector>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"

class UniqueOccurrences {
public:
    bool uniqueOccurrences(const std::vector<int>& arr) {
        MyHashMap<int, int> count;
        for (int x : arr) ++count[x];
        MyHashSet<int> seen;
        for (int c : count.values()) {
            if (!seen.insert(c)) return false;
        }
        return true;
    }
};
