#pragma once

#include <bit>
#include <string>

class PalindromicSubsequences {
public:
    int countPalindromicSubsequence(const std::string& s) {
        int total = 0;
        for (char c = 'a'; c <= 'z'; ++c) {
            int first = static_cast<int>(s.find(c)), last = static_cast<int>(s.rfind(c)), middle = 0;
            for (int i = first + 1; i < last; ++i) middle |= 1 << (s[i] - 'a');
            total += std::popcount(static_cast<unsigned>(middle));
        }
        return total;
    }
};
