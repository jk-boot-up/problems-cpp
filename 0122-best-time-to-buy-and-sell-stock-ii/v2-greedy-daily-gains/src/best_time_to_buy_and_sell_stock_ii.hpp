#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BestTimeToBuyAndSellStockII {
public:
    int maxProfit(const std::vector<int>& prices) {
        int profit = 0;
        for (int i = 1; i < std::ssize(prices); ++i) {
            profit += std::max(0, prices[i] - prices[i - 1]);
        }
        return profit;
    }
};
