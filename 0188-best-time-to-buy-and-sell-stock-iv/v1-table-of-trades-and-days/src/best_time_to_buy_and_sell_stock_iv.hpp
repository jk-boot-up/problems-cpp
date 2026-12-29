#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BestTimeToBuyAndSellStockIV {
public:
    int maxProfit(int k, const std::vector<int>& prices) {
        int n = std::ssize(prices);
        int trades = std::min(k, n / 2);
        std::vector<std::vector<int>> best(trades + 1, std::vector<int>(n));
        for (int t = 1; t <= trades; ++t) {
            int bought = -prices[0];
            for (int day = 1; day < n; ++day) {
                best[t][day] = std::max(best[t][day - 1], bought + prices[day]);
                bought = std::max(bought, best[t - 1][day] - prices[day]);
            }
        }
        return n == 0 ? 0 : best[trades][n - 1];
    }
};
