#pragma once

#include <bit>
#include <string>
#include <vector>

class PalindromicSubsequences {
public:
    int countPalindromicSubsequence(const std::string& s) {
        std::vector<int> count(26);
        std::vector<int> outer(26);
        int left = 0, right = 0;
        for (char c : s) {
            ++count[c - 'a'];
            right |= 1 << (c - 'a');
        }
        for (char c : s) {
            int i = c - 'a';
            if (--count[i] == 0) right &= ~(1 << i);
            outer[i] |= left & right;
            left |= 1 << i;
        }
        int total = 0;
        for (int mask : outer) total += std::popcount(static_cast<unsigned>(mask));
        return total;
    }
};
