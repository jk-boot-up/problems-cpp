#pragma once

#include <algorithm>
#include <string>

class LongestPalindromicSubsequence {
public:
    int longestPalindromeSubseq(const std::string& s) { return longest(s, 0, static_cast<int>(s.size()) - 1); }

private:
    int longest(const std::string& s, int i, int j) {
        if (i > j) return 0;
        if (i == j) return 1;
        if (s[i] == s[j]) return longest(s, i + 1, j - 1) + 2;
        return std::max(longest(s, i + 1, j), longest(s, i, j - 1));
    }
};
