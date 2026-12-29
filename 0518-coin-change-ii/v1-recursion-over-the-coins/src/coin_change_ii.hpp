#pragma once

#include <iterator>
#include <vector>

class CoinChangeII {
public:
    int change(int amount, const std::vector<int>& coins) { return count(coins, 0, amount); }

private:
    int count(const std::vector<int>& coins, int i, int left) {
        if (left == 0) return 1;
        if (left < 0 || i == std::ssize(coins)) return 0;
        return count(coins, i, left - coins[i]) + count(coins, i + 1, left);
    }
};
