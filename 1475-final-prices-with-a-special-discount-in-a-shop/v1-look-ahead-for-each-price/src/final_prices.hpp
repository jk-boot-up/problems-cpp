#pragma once

#include <iterator>
#include <vector>

class FinalPrices {
public:
    std::vector<int> finalPrices(const std::vector<int>& prices) {
        std::vector<int> out = prices;
        for (int i = 0; i < std::ssize(prices); ++i) {
            int j = i + 1;
            while (j < std::ssize(prices) && prices[j] > prices[i]) ++j;
            if (j < std::ssize(prices)) out[i] -= prices[j];
        }
        return out;
    }
};
