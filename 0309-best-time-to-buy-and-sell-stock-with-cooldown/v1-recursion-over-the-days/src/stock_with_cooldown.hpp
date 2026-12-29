#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class StockWithCooldown {
public:
    int maxProfit(const std::vector<int>& prices) { return best(prices, 0, false); }

private:
    int best(const std::vector<int>& prices, int day, bool share) {
        if (day >= std::ssize(prices)) return 0;
        int wait = best(prices, day + 1, share);
        int trade = share ? prices[day] + best(prices, day + 2, false) : -prices[day] + best(prices, day + 1, true);
        return std::max(wait, trade);
    }
};
