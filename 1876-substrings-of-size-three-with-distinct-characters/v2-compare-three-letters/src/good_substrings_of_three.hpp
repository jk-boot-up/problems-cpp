#pragma once

#include <iterator>
#include <string>

class GoodSubstringsOfThree {
public:
    int countGoodSubstrings(const std::string& s) {
        int good = 0;
        for (int i = 2; i < std::ssize(s); ++i) {
            char a = s[i - 2], b = s[i - 1], c = s[i];
            if (a != b && b != c && a != c) ++good;
        }
        return good;
    }
};
