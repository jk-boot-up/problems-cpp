#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class MinimumDeleteSum {
public:
    int minimumDeleteSum(const std::string& s1, const std::string& s2) {
        int m = std::ssize(s1), n = std::ssize(s2);
        std::vector<int> dp(n + 1);
        for (int j = 1; j <= n; ++j) dp[j] = dp[j - 1] + s2[j - 1];
        for (int i = 1; i <= m; ++i) {
            int diag = dp[0];
            dp[0] += s1[i - 1];
            for (int j = 1; j <= n; ++j) {
                int up = dp[j];
                if (s1[i - 1] == s2[j - 1]) dp[j] = diag;
                else dp[j] = std::min(dp[j] + s1[i - 1], dp[j - 1] + s2[j - 1]);
                diag = up;
            }
        }
        return dp[n];
    }
};
