#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class BestTimeToBuyAndSellStockIII {
public:
    int maxProfit(const std::vector<int>& prices) {
        int buy1 = INT_MIN, sell1 = 0, buy2 = INT_MIN, sell2 = 0;
        for (int p : prices) {
            buy1 = std::max(buy1, -p);
            sell1 = std::max(sell1, buy1 + p);
            buy2 = std::max(buy2, sell1 - p);
            sell2 = std::max(sell2, buy2 + p);
        }
        return sell2;
    }
};
