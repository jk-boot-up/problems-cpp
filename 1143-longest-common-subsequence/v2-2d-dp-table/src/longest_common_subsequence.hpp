#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class LongestCommonSubsequence {
public:
    int longestCommonSubsequence(const std::string& text1, const std::string& text2) {
        int m = std::ssize(text1), n = std::ssize(text2);
        std::vector<std::vector<int>> dp(m + 1, std::vector<int>(n + 1));
        for (int i = 1; i <= m; ++i) {
            for (int j = 1; j <= n; ++j) {
                dp[i][j] = text1[i - 1] == text2[j - 1] ? dp[i - 1][j - 1] + 1 : std::max(dp[i - 1][j], dp[i][j - 1]);
            }
        }
        return dp[m][n];
    }
};
