#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class PerfectSquares {
public:
    int numSquares(int n) {
        std::vector<int> dp(n + 1);
        for (int i = 1; i <= n; ++i) {
            dp[i] = INT_MAX;
            for (int j = 1; j * j <= i; ++j) dp[i] = std::min(dp[i], dp[i - j * j] + 1);
        }
        return dp[n];
    }
};
