#pragma once

#include <iterator>
#include <string>

class CountVowelSubstrings {
public:
    int countVowelSubstrings(const std::string& word) {
        int total = 0;
        for (int i = 0; i < std::ssize(word); ++i) {
            int mask = 0;
            for (int j = i; j < std::ssize(word); ++j) {
                int v = static_cast<int>(std::string("aeiou").find(word[j]));
                if (v < 0) break;
                mask |= 1 << v;
                if (mask == 31) ++total;
            }
        }
        return total;
    }
};
