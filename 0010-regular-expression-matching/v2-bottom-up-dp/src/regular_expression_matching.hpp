#pragma once

#include <iterator>
#include <string>
#include <vector>

class RegularExpressionMatching {
public:
    bool isMatch(const std::string& s, const std::string& p) {
        int m = std::ssize(s), n = std::ssize(p);
        std::vector<std::vector<bool>> dp(m + 1, std::vector<bool>(n + 1));
        dp[m][n] = true;
        for (int i = m; i >= 0; --i) {
            for (int j = n - 1; j >= 0; --j) {
                bool first = i < m && (p[j] == s[i] || p[j] == '.');
                if (j + 1 < n && p[j + 1] == '*') {
                    dp[i][j] = dp[i][j + 2] || (first && dp[i + 1][j]);
                } else {
                    dp[i][j] = first && dp[i + 1][j + 1];
                }
            }
        }
        return dp[0][0];
    }
};
