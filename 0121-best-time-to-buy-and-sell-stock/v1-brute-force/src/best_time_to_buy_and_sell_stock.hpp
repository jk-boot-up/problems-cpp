#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BestTimeToBuyAndSellStock {
public:
    int maxProfit(const std::vector<int>& prices) {
        int best = 0;
        for (int i = 0; i < std::ssize(prices); ++i) {
            for (int j = i + 1; j < std::ssize(prices); ++j) {
                best = std::max(best, prices[j] - prices[i]);
            }
        }
        return best;
    }
};
