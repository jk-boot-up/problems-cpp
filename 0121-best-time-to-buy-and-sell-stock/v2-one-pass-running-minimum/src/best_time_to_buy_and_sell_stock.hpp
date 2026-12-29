#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class BestTimeToBuyAndSellStock {
public:
    int maxProfit(const std::vector<int>& prices) {
        int minPrice = INT_MAX, best = 0;
        for (int p : prices) {
            minPrice = std::min(minPrice, p);
            best = std::max(best, p - minPrice);
        }
        return best;
    }
};
