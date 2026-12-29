#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class MaxSubstringOccurrences {
public:
    int maxFreq(const std::string& s, int maxLetters, int minSize, int /* maxSize */) {
        MyHashMap<std::string, int> seen;
        std::vector<int> count(128);
        int different = 0, best = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            if (count[s[i]]++ == 0) ++different;
            if (i >= minSize && --count[s[i - minSize]] == 0) --different;
            if (i >= minSize - 1 && different <= maxLetters) {
                best = std::max(best, ++seen[s.substr(i - minSize + 1, minSize)]);
            }
        }
        return best;
    }
};
