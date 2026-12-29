#pragma once

#include <algorithm>
#include <bit>
#include <iterator>
#include <string>

#include "my_hash_map.hpp"

class MaxSubstringOccurrences {
public:
    int maxFreq(const std::string& s, int maxLetters, int minSize, int maxSize) {
        MyHashMap<std::string, int> seen;
        int best = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            int letters = 0;
            for (int j = i; j < std::ssize(s) && j < i + maxSize; ++j) {
                letters |= 1 << (s[j] - 'a');
                if (std::popcount(static_cast<unsigned>(letters)) > maxLetters) break;
                if (j - i + 1 >= minSize) best = std::max(best, ++seen[s.substr(i, j + 1 - i)]);
            }
        }
        return best;
    }
};
