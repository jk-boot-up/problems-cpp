#pragma once

#include <vector>

class CoinChangeII {
public:
    int change(int amount, const std::vector<int>& coins) {
        std::vector<unsigned> ways(amount + 1);
        ways[0] = 1;
        for (int c : coins) {
            for (int a = c; a <= amount; ++a) ways[a] += ways[a - c];
        }
        return static_cast<int>(ways[amount]);
    }
};
