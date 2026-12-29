#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class JumpGameII {
public:
    int jump(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> dp(n, INT_MAX);
        dp[0] = 0;
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j <= std::min(n - 1, i + nums[i]); ++j) {
                dp[j] = std::min(dp[j], dp[i] + 1);
            }
        }
        return dp[n - 1];
    }
};
