#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class StockWithCooldown {
public:
    int maxProfit(const std::vector<int>& prices) {
        int hold = INT_MIN, sold = 0, rest = 0;
        for (int p : prices) {
            int prevSold = sold;
            sold = hold + p;
            hold = std::max(hold, rest - p);
            rest = std::max(rest, prevSold);
        }
        return std::max(sold, rest);
    }
};
