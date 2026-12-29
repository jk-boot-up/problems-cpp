#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class LongestVowelsInOrder {
public:
    int longestBeautifulSubstring(const std::string& word) {
        int best = 0, length = 1, kinds = 1;
        for (int i = 1; i < std::ssize(word); ++i) {
            char last = word[i - 1], c = word[i];
            if (c < last) length = kinds = 0;
            ++length;
            if (c != last) ++kinds;
            if (kinds == 5) best = std::max(best, length);
        }
        return best;
    }
};
