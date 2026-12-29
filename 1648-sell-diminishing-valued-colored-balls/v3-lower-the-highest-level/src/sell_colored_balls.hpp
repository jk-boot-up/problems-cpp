#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SellColoredBalls {
public:
    int maxProfit(std::vector<int> inventory, int orders) {
        std::sort(inventory.begin(), inventory.end());
        long long mod = 1'000'000'007, total = 0, left = orders;
        int n = std::ssize(inventory);
        for (int i = n - 1; left > 0; --i) {
            long long width = n - i, high = inventory[i], low = i > 0 ? inventory[i - 1] : 0;
            long long levels = std::min(high - low, left / width);
            long long bottom = high - levels;
            total = (total + (high + bottom + 1) * levels / 2 % mod * width) % mod;
            left -= levels * width;
            if (bottom > low) {
                // not enough orders for another full level
                total = (total + bottom * left) % mod;
                left = 0;
            }
        }
        return static_cast<int>(total);
    }
};
