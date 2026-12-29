#pragma once

#include <iterator>
#include <string>

class PalindromicSubstrings {
public:
    int countSubstrings(const std::string& s) {
        int count = 0;
        for (int c = 0; c < 2 * std::ssize(s) - 1; ++c) {
            int l = c / 2, r = l + c % 2;
            while (l >= 0 && r < std::ssize(s) && s[l] == s[r]) {
                ++count;
                --l;
                ++r;
            }
        }
        return count;
    }
};
