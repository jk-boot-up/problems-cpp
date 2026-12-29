#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MinCostInTime {
public:
    int minCost(int maxTime, const std::vector<std::vector<int>>& edges, const std::vector<int>& passingFees) {
        int n = std::ssize(passingFees), none = 1'000'000'000, best = none;
        std::vector<std::vector<int>> cost(maxTime + 1, std::vector<int>(n, none));
        cost[0][0] = passingFees[0];
        for (int t = 1; t <= maxTime; ++t) {
            for (const std::vector<int>& e : edges) {
                if (e[2] > t) continue;
                const std::vector<int>& before = cost[t - e[2]];
                cost[t][e[1]] = std::min(cost[t][e[1]], before[e[0]] + passingFees[e[1]]);
                cost[t][e[0]] = std::min(cost[t][e[0]], before[e[1]] + passingFees[e[0]]);
            }
            best = std::min(best, cost[t][n - 1]);
        }
        return best >= none ? -1 : best;
    }
};
