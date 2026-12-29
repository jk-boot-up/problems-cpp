#pragma once

#include <algorithm>
#include <vector>

class MinCostClimbingStairs {
public:
    int minCostClimbingStairs(const std::vector<int>& cost) { return reach(cost, static_cast<int>(cost.size())); }

private:
    int reach(const std::vector<int>& cost, int step) {
        if (step < 2) return 0;
        return std::min(reach(cost, step - 1) + cost[step - 1], reach(cost, step - 2) + cost[step - 2]);
    }
};
