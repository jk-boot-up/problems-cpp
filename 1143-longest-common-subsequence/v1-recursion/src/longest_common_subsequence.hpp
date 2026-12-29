#pragma once

#include <algorithm>
#include <string>

class LongestCommonSubsequence {
public:
    int longestCommonSubsequence(const std::string& text1, const std::string& text2) {
        return longest(text1, static_cast<int>(text1.size()), text2, static_cast<int>(text2.size()));
    }

private:
    int longest(const std::string& a, int i, const std::string& b, int j) {
        if (i == 0 || j == 0) return 0;
        if (a[i - 1] == b[j - 1]) return longest(a, i - 1, b, j - 1) + 1;
        return std::max(longest(a, i - 1, b, j), longest(a, i, b, j - 1));
    }
};
