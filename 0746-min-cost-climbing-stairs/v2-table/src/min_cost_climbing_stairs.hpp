#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MinCostClimbingStairs {
public:
    int minCostClimbingStairs(const std::vector<int>& cost) {
        std::vector<int> reach(cost.size() + 1);
        for (int i = 2; i <= std::ssize(cost); ++i)
            reach[i] = std::min(reach[i - 1] + cost[i - 1], reach[i - 2] + cost[i - 2]);
        return reach[std::ssize(cost)];
    }
};
