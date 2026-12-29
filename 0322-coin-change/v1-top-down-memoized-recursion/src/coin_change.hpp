#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class CoinChange {
    std::vector<int> memo;

public:
    int coinChange(const std::vector<int>& coins, int amount) {
        memo.assign(amount + 1, INT_MIN);
        return solve(coins, amount);
    }

private:
    int solve(const std::vector<int>& coins, int a) {
        if (a == 0) return 0;
        if (memo[a] != INT_MIN) return memo[a];
        int best = INT_MAX;
        for (int c : coins) {
            if (c <= a) {
                int sub = solve(coins, a - c);
                if (sub >= 0) best = std::min(best, sub + 1);
            }
        }
        return memo[a] = best == INT_MAX ? -1 : best;
    }
};
