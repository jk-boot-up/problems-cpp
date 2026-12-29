#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BestTimeToBuyAndSellStockIII {
public:
    int maxProfit(const std::vector<int>& prices) {
        int n = std::ssize(prices);
        std::vector<int> before(n);
        int lowest = prices[0];
        for (int i = 1; i < n; ++i) {
            lowest = std::min(lowest, prices[i]);
            before[i] = std::max(before[i - 1], prices[i] - lowest);
        }
        int highest = 0, after = 0, best = 0;
        for (int i = n - 1; i >= 0; --i) {
            highest = std::max(highest, prices[i]);
            after = std::max(after, highest - prices[i]);
            best = std::max(best, before[i] + after);
        }
        return best;
    }
};
