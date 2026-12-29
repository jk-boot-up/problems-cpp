#pragma once

#include <algorithm>
#include <cstdlib>
#include <map>
#include <vector>

class RearrangingFruits {
public:
    long long minCost(const std::vector<int>& basket1, const std::vector<int>& basket2) {
        std::map<int, int> surplus;  // cost -> how many more basket1 has
        for (int x : basket1) ++surplus[x];
        for (int x : basket2) --surplus[x];
        long long moving = 0;
        for (const auto& [value, n] : surplus) {
            if (n % 2 != 0) return -1;
            moving += std::abs(n) / 2;
        }
        long long swaps = moving / 2, cost = 0;
        int cheapest = surplus.begin()->first;
        for (const auto& [value, n] : surplus) {
            long long now = std::min<long long>(swaps, std::abs(n) / 2);
            cost += now * std::min(value, 2 * cheapest);
            swaps -= now;
        }
        return cost;
    }
};
