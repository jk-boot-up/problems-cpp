#pragma once

#include <string>
#include <vector>

class LongestPalindrome {
public:
    int longestPalindrome(const std::string& s) {
        std::vector<int> count(128);
        for (char c : s) ++count[c];
        int length = 0;
        bool odd = false;
        for (int c : count) {
            length += c / 2 * 2;
            if (c % 2 == 1) odd = true;
        }
        return length + (odd ? 1 : 0);
    }
};
