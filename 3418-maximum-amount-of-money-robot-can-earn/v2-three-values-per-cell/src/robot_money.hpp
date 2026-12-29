#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class RobotMoney {
public:
    int maximumAmount(const std::vector<std::vector<int>>& coins) {
        int n = std::ssize(coins[0]);
        std::vector<std::vector<int>> best(n + 1, std::vector<int>(3, INT_MIN / 2));
        // best[0]: border on the left
        std::fill(best[1].begin(), best[1].end(), 0);  // so that the first cell has a predecessor
        for (const std::vector<int>& row : coins) {
            for (int c = 1; c <= n; ++c) {
                for (int k = 2; k >= 0; --k) {
                    int value = std::max(best[c][k], best[c - 1][k]) + row[c - 1];
                    if (k > 0) value = std::max(value, std::max(best[c][k - 1], best[c - 1][k - 1]));
                    best[c][k] = value;
                }
            }
        }
        return best[n][2];
    }
};
