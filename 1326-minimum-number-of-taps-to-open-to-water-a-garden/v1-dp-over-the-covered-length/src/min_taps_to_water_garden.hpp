#pragma once

#include <algorithm>
#include <vector>

class MinTapsToWaterGarden {
public:
    int minTaps(int n, const std::vector<int>& ranges) {
        std::vector<int> dp(n + 1, n + 2);
        dp[0] = 0;
        for (int i = 0; i <= n; ++i) {
            int l = std::max(0, i - ranges[i]), r = std::min(n, i + ranges[i]);
            for (int x = l + 1; x <= r; ++x) dp[x] = std::min(dp[x], dp[l] + 1);
        }
        return dp[n] > n + 1 ? -1 : dp[n];
    }
};
