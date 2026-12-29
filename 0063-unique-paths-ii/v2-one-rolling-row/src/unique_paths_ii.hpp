#pragma once

#include <iterator>
#include <vector>

class UniquePathsII {
public:
    int uniquePathsWithObstacles(const std::vector<std::vector<int>>& obstacleGrid) {
        int n = std::ssize(obstacleGrid[0]);
        std::vector<int> dp(n);
        dp[0] = 1;
        for (const std::vector<int>& row : obstacleGrid) {
            for (int j = 0; j < n; ++j) {
                if (row[j] == 1) dp[j] = 0;
                else if (j > 0) dp[j] += dp[j - 1];
            }
        }
        return dp[n - 1];
    }
};
