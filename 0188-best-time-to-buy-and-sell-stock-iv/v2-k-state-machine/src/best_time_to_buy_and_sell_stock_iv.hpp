#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class BestTimeToBuyAndSellStockIV {
public:
    int maxProfit(int k, const std::vector<int>& prices) {
        int n = std::ssize(prices);
        if (k >= n / 2) {
            int profit = 0;
            for (int i = 1; i < n; ++i) profit += std::max(0, prices[i] - prices[i - 1]);
            return profit;
        }
        std::vector<int> buy(k + 1);
        std::vector<int> sell(k + 1);
        std::fill(buy.begin(), buy.end(), INT_MIN);
        for (int p : prices) {
            for (int t = 1; t <= k; ++t) {
                buy[t] = std::max(buy[t], sell[t - 1] - p);
                sell[t] = std::max(sell[t], buy[t] + p);
            }
        }
        return sell[k];
    }
};
