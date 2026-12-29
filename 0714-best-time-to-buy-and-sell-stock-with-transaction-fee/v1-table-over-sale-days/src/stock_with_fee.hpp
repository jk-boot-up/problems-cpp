#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class StockWithFee {
public:
    int maxProfit(const std::vector<int>& prices, int fee) {
        int n = std::ssize(prices);
        std::vector<int> best(n + 1);
        for (int i = 1; i <= n; ++i) {
            best[i] = best[i - 1];
            for (int j = 0; j < i; ++j) best[i] = std::max(best[i], best[j] + prices[i - 1] - prices[j] - fee);
        }
        return best[n];
    }
};
