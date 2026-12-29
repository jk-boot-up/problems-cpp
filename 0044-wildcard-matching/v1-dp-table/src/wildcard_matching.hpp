#pragma once

#include <iterator>
#include <string>
#include <vector>

class WildcardMatching {
public:
    bool isMatch(const std::string& s, const std::string& p) {
        int m = std::ssize(s), n = std::ssize(p);
        std::vector<std::vector<bool>> dp(m + 1, std::vector<bool>(n + 1));
        dp[0][0] = true;
        for (int j = 1; j <= n && p[j - 1] == '*'; ++j) dp[0][j] = true;
        for (int i = 1; i <= m; ++i) {
            for (int j = 1; j <= n; ++j) {
                char c = p[j - 1];
                if (c == '*') dp[i][j] = dp[i][j - 1] || dp[i - 1][j];
                else dp[i][j] = (c == '?' || c == s[i - 1]) && dp[i - 1][j - 1];
            }
        }
        return dp[m][n];
    }
};
