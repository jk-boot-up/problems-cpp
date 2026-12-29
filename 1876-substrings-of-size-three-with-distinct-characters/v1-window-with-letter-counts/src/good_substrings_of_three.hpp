#pragma once

#include <iterator>
#include <string>
#include <vector>

class GoodSubstringsOfThree {
public:
    int countGoodSubstrings(const std::string& s) {
        int size = 3, different = 0, good = 0;
        std::vector<int> count(26);
        for (int i = 0; i < std::ssize(s); ++i) {
            if (count[s[i] - 'a']++ == 0) ++different;
            if (i >= size && --count[s[i - size] - 'a'] == 0) --different;
            if (different == size) ++good;
        }
        return good;
    }
};
