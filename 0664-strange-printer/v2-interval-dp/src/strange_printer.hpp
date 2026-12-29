#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class StrangePrinter {
public:
    int strangePrinter(const std::string& s) {
        int n = std::ssize(s);
        std::vector<std::vector<int>> dp(n + 1, std::vector<int>(n + 1));  // dp[i][j]: turns for s[i, j)
        for (int i = n - 1; i >= 0; --i) {
            for (int j = i + 1; j <= n; ++j) {
                dp[i][j] = 1 + dp[i + 1][j];
                for (int k = i + 1; k < j; ++k)
                    if (s[k] == s[i]) dp[i][j] = std::min(dp[i][j], dp[i][k] + dp[k + 1][j]);
            }
        }
        return dp[0][n];
    }
};
