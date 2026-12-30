#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class JobScheduling {
public:
    int jobScheduling(const std::vector<int>& startTime, const std::vector<int>& endTime,
                      const std::vector<int>& profit) {
        int n = std::ssize(profit);
        std::vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return endTime[a] < endTime[b]; });
        std::vector<int> ends(n);
        std::vector<int> dp(n + 1);
        for (int i = 0; i < n; ++i) ends[i] = endTime[order[i]];
        for (int i = 1; i <= n; ++i) {
            int job = order[i - 1], lo = 0, hi = i - 1;
            while (lo < hi) {
                // count jobs ending at or before this start
                int mid = std::midpoint(lo, hi);
                if (ends[mid] <= startTime[job]) lo = mid + 1;
                else hi = mid;
            }
            dp[i] = std::max(dp[i - 1], dp[lo] + profit[job]);
        }
        return dp[n];
    }
};
