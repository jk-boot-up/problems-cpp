#pragma once

#include <iterator>
#include <string>

class CountBinarySubstrings {
public:
    int countBinarySubstrings(const std::string& s) {
        int total = 0;
        for (int i = 1; i < std::ssize(s); ++i) {
            char left = s[i - 1], right = s[i];
            if (left == right) continue;
            for (int a = i - 1, b = i; a >= 0 && b < std::ssize(s) && s[a] == left && s[b] == right; --a, ++b) ++total;
        }
        return total;
    }
};
