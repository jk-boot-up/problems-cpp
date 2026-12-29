#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <optional>
#include <vector>

class RobotMoney {
    std::vector<std::vector<int>> coins;
    std::vector<std::vector<std::vector<std::optional<int>>>> memo;

public:
    int maximumAmount(const std::vector<std::vector<int>>& coins) {
        this->coins = coins;
        memo = std::vector<std::vector<std::vector<std::optional<int>>>>(
            coins.size(),
            std::vector<std::vector<std::optional<int>>>(coins[0].size(), std::vector<std::optional<int>>(3)));
        return profit(0, 0, 2);
    }

private:
    int profit(int r, int c, int left) {
        int m = std::ssize(coins), n = std::ssize(coins[0]);
        if (r == m || c == n) return INT_MIN / 2;
        if (memo[r][c][left].has_value()) return *memo[r][c][left];
        bool goal = r == m - 1 && c == n - 1;
        int best = coins[r][c] + (goal ? 0 : std::max(profit(r + 1, c, left), profit(r, c + 1, left)));
        if (coins[r][c] < 0 && left > 0)
            best = std::max(best, goal ? 0 : std::max(profit(r + 1, c, left - 1), profit(r, c + 1, left - 1)));
        memo[r][c][left] = best;
        return best;
    }
};
