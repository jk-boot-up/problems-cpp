#pragma once

#include <string>
#include <vector>

#include "my_hash_set.hpp"

class UniqueFrequencies {
public:
    int minDeletions(const std::string& s) {
        std::vector<int> count(26);
        for (char c : s) ++count[c - 'a'];
        MyHashSet<int> used;
        int deletions = 0;
        for (int f : count) {
            for (; f > 0 && used.contains(f); --f) ++deletions;
            if (f > 0) used.insert(f);
        }
        return deletions;
    }
};
