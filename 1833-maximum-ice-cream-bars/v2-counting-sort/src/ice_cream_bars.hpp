#pragma once

#include <algorithm>
#include <vector>

class IceCreamBars {
public:
    int maxIceCream(const std::vector<int>& costs, int coins) {
        int highest = 0, bars = 0;
        for (int c : costs) highest = std::max(highest, c);
        std::vector<int> count(highest + 1);
        for (int c : costs) ++count[c];
        for (int price = 1; price <= highest && price <= coins; ++price) {
            int buy = std::min(count[price], coins / price);
            bars += buy;
            coins -= buy * price;
        }
        return bars;
    }
};
