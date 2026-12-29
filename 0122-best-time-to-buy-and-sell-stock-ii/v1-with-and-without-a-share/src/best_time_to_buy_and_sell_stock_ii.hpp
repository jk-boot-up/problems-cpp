#pragma once

#include <algorithm>
#include <vector>

class BestTimeToBuyAndSellStockII {
public:
    int maxProfit(const std::vector<int>& prices) {
        int cash = 0, share = -prices[0];
        for (int price : prices) {
            cash = std::max(cash, share + price);
            share = std::max(share, cash - price);
        }
        return cash;
    }
};
