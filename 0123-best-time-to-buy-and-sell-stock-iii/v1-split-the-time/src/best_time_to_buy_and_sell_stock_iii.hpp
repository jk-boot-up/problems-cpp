#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BestTimeToBuyAndSellStockIII {
public:
    int maxProfit(const std::vector<int>& prices) {
        int best = 0;
        for (int split = 0; split < std::ssize(prices); ++split)
            best =
                std::max(best, single(prices, 0, split) + single(prices, split, static_cast<int>(prices.size()) - 1));
        return best;
    }

private:
    int single(const std::vector<int>& prices, int from, int to) {
        int lowest = prices[from], profit = 0;
        for (int i = from; i <= to; ++i) {
            lowest = std::min(lowest, prices[i]);
            profit = std::max(profit, prices[i] - lowest);
        }
        return profit;
    }
};
