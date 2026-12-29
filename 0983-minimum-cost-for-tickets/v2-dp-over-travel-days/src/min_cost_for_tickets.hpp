#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MinCostForTickets {
public:
    int mincostTickets(const std::vector<int>& days, const std::vector<int>& costs) {
        std::vector<int> length = {1, 7, 30};
        std::vector<int> from(3);
        std::vector<int> dp(days.size() + 1);
        for (int i = 1; i <= std::ssize(days); ++i) {
            dp[i] = INT_MAX;
            for (int k = 0; k < 3; ++k) {
                while (days[from[k]] <= days[i - 1] - length[k]) ++from[k];
                dp[i] = std::min(dp[i], dp[from[k]] + costs[k]);
            }
        }
        return dp[std::ssize(days)];
    }
};
