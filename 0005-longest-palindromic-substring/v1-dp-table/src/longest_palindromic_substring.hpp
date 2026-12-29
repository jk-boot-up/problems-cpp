#pragma once

#include <iterator>
#include <string>
#include <vector>

class LongestPalindromicSubstring {
public:
    std::string longestPalindrome(const std::string& s) {
        int n = std::ssize(s), bestStart = 0, bestLen = 1;
        std::vector<std::vector<bool>> pal(n, std::vector<bool>(n));
        for (int len = 1; len <= n; ++len) {
            for (int i = 0; i + len - 1 < n; ++i) {
                int j = i + len - 1;
                pal[i][j] = s[i] == s[j] && (len < 3 || pal[i + 1][j - 1]);
                if (pal[i][j] && len > bestLen) {
                    bestLen = len;
                    bestStart = i;
                }
            }
        }
        return s.substr(bestStart, bestLen);
    }
};
