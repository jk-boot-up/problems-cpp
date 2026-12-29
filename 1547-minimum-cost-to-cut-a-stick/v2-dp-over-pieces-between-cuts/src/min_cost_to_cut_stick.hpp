#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MinCostToCutStick {
public:
    int minCost(int n, const std::vector<int>& cuts) {
        std::vector<int> at = cuts;
        at.push_back(0);
        at.push_back(n);
        std::sort(at.begin(), at.end());
        int m = std::ssize(at);
        std::vector<std::vector<int>> cost(m, std::vector<int>(m));
        for (int width = 2; width < m; ++width) {
            for (int i = 0; i + width < m; ++i) {
                int j = i + width;
                cost[i][j] = INT_MAX;
                for (int k = i + 1; k < j; ++k) {
                    cost[i][j] = std::min(cost[i][j], cost[i][k] + cost[k][j] + at[j] - at[i]);
                }
            }
        }
        return cost[0][m - 1];
    }
};
