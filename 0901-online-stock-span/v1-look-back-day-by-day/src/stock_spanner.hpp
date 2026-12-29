#pragma once

#include <iterator>
#include <vector>

class StockSpanner {
    std::vector<int> prices;

public:
    int next(int price) {
        prices.push_back(price);
        int span = 0;
        for (int i = std::ssize(prices) - 1; i >= 0 && prices[i] <= price; --i) ++span;
        return span;
    }
};
