#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class LongestPalindromicSubsequence {
public:
    int longestPalindromeSubseq(const std::string& s) {
        int n = std::ssize(s);
        std::vector<std::vector<int>> dp(n, std::vector<int>(n));
        for (int i = n - 1; i >= 0; --i) {
            dp[i][i] = 1;
            for (int j = i + 1; j < n; ++j) {
                dp[i][j] = s[i] == s[j] ? dp[i + 1][j - 1] + 2 : std::max(dp[i + 1][j], dp[i][j - 1]);
            }
        }
        return dp[0][n - 1];
    }
};
