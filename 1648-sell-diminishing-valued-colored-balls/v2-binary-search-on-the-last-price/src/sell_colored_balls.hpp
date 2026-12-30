#pragma once

#include <algorithm>
#include <numeric>
#include <vector>

class SellColoredBalls {
public:
    int maxProfit(const std::vector<int>& inventory, int orders) {
        long long lo = 1, hi = 1;
        for (int x : inventory) hi = std::max(hi, x + 1LL);
        while (lo < hi) {
            long long mid = std::midpoint(lo, hi), count = 0;
            for (int x : inventory) count += std::max<long long>(0, x - mid + 1);
            if (count <= orders) hi = mid;
            else lo = mid + 1;
        }
        long long mod = 1'000'000'007, total = 0, left = orders;
        for (int x : inventory) {
            if (x < lo) continue;
            left -= x - lo + 1;
            total = (total + (x + lo) * (x - lo + 1) / 2) % mod;
        }
        return static_cast<int>((total + left * (lo - 1)) % mod);
    }
};
