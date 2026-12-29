#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MinCostClimbingStairs {
public:
    int minCostClimbingStairs(const std::vector<int>& cost) {
        int a = 0, b = 0;  // cheapest cost to stand on step i-2 and i-1
        for (int i = 2; i <= std::ssize(cost); ++i) {
            int c = std::min(b + cost[i - 1], a + cost[i - 2]);
            a = b;
            b = c;
        }
        return b;
    }
};
