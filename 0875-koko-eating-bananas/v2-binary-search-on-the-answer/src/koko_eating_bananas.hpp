#pragma once

#include <algorithm>
#include <numeric>
#include <vector>

class KokoEatingBananas {
public:
    int minEatingSpeed(const std::vector<int>& piles, int h) {
        int lo = 1, hi = *std::max_element(piles.begin(), piles.end());
        while (lo < hi) {
            int k = std::midpoint(lo, hi);
            long long hours = 0;
            for (int p : piles) hours += (p - 1) / k + 1;  // ceil(p / k) without overflow
            if (hours <= h) hi = k;
            else lo = k + 1;
        }
        return lo;
    }
};
