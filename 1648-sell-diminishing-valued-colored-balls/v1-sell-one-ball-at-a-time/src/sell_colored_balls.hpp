#pragma once

#include <queue>
#include <vector>

class SellColoredBalls {
public:
    int maxProfit(const std::vector<int>& inventory, int orders) {
        std::priority_queue<int> piles(inventory.begin(), inventory.end());
        long long total = 0;
        for (; orders > 0; --orders) {
            int x = piles.top();
            piles.pop();
            total += x;
            if (x > 1) piles.push(x - 1);
        }
        return static_cast<int>(total % 1'000'000'007);
    }
};
