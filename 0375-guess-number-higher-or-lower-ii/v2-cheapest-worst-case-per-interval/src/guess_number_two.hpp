#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class GuessNumberTwo {
public:
    int getMoneyAmount(int n) {
        std::vector<std::vector<int>> cost(n + 2, std::vector<int>(n + 2));
        for (int lo = n - 1; lo > 0; --lo) {
            for (int hi = lo + 1; hi <= n; ++hi) {
                cost[lo][hi] = INT_MAX;
                for (int x = lo; x < hi; ++x)
                    cost[lo][hi] = std::min(cost[lo][hi], x + std::max(cost[lo][x - 1], cost[x + 1][hi]));
            }
        }
        return cost[1][n];
    }
};
