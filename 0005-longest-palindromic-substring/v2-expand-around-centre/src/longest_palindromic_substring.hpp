#pragma once

#include <iterator>
#include <string>

class LongestPalindromicSubstring {
public:
    std::string longestPalindrome(const std::string& s) {
        int bestStart = 0, bestLen = 0;
        for (int center = 0; center < 2 * std::ssize(s) - 1; ++center) {
            int l = center / 2, r = l + center % 2;
            while (l >= 0 && r < std::ssize(s) && s[l] == s[r]) {
                --l;
                ++r;
            }
            if (r - l - 1 > bestLen) {
                bestLen = r - l - 1;
                bestStart = l + 1;
            }
        }
        return s.substr(bestStart, bestLen);
    }
};
