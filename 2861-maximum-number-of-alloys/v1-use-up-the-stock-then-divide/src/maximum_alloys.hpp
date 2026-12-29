#pragma once

#include <algorithm>
#include <climits>
#include <numeric>
#include <vector>

class MaximumAlloys {
public:
    int maxNumberOfAlloys(int n, int /* k */, int budget, const std::vector<std::vector<int>>& composition,
                          const std::vector<int>& stock, const std::vector<int>& cost) {
        long long best = 0;
        for (const std::vector<int>& need : composition) {
            std::vector<int> order(n);
            std::iota(order.begin(), order.end(), 0);
            auto lasts = [&](int metal) { return stock[metal] / need[metal]; };  // alloys until the stock runs out
            std::sort(order.begin(), order.end(), [&](int a, int b) { return lasts(a) < lasts(b); });
            long long rate = 0, fixed = 0;  // price for x alloys: rate * x - fixed
            long long reachable = 0;
            for (int i = 0; i < n; ++i) {
                int j = order[i];
                rate += static_cast<long long>(need[j]) * cost[j];
                fixed += static_cast<long long>(stock[j]) * cost[j];
                long long x = (budget + fixed) / rate, runsOut = i + 1 < n ? lasts(order[i + 1]) : LLONG_MAX;
                reachable = std::max<long long>(lasts(j), std::min(x, runsOut));
                if (x <= runsOut) break;
            }
            best = std::max(best, reachable);
        }
        return static_cast<int>(best);
    }
};
