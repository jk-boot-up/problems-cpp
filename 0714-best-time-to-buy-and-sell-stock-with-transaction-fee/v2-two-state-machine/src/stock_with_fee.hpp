#pragma once

#include <algorithm>
#include <vector>

class StockWithFee {
public:
    int maxProfit(const std::vector<int>& prices, int fee) {
        int cash = 0, hold = -prices[0];
        for (int p : prices) {
            cash = std::max(cash, hold + p - fee);
            hold = std::max(hold, cash - p);
        }
        return cash;
    }
};
