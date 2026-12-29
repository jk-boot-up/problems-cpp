#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class IceCreamBars {
public:
    int maxIceCream(const std::vector<int>& costs, int coins) {
        std::vector<int> sorted = costs;
        std::sort(sorted.begin(), sorted.end());
        int bars = 0;
        while (bars < std::ssize(sorted) && sorted[bars] <= coins) coins -= sorted[bars++];
        return bars;
    }
};
