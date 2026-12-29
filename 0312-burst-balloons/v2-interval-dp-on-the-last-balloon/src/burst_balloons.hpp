#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BurstBalloons {
public:
    int maxCoins(const std::vector<int>& nums) {
        int n = std::ssize(nums) + 2;
        std::vector<int> a(n);
        a[0] = a[n - 1] = 1;
        std::copy_n(nums.begin(), std::ssize(nums), a.begin() + 1);
        std::vector<std::vector<int>> dp(n, std::vector<int>(n));
        for (int gap = 2; gap < n; ++gap) {
            for (int l = 0; l + gap < n; ++l) {
                int r = l + gap;
                for (int k = l + 1; k < r; ++k) {
                    dp[l][r] = std::max(dp[l][r], dp[l][k] + a[l] * a[k] * a[r] + dp[k][r]);
                }
            }
        }
        return dp[0][n - 1];
    }
};
