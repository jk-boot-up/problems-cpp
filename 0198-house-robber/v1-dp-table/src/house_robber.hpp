#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class HouseRobber {
public:
    int rob(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> dp(n + 1);  // dp[i] = best using the first i houses
        dp[1] = nums[0];
        for (int i = 2; i <= n; ++i) {
            dp[i] = std::max(dp[i - 1], dp[i - 2] + nums[i - 1]);
        }
        return dp[n];
    }
};
