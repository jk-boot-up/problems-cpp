#pragma once

#include <algorithm>
#include <vector>

class ClosestPrimes {
public:
    std::vector<int> closestPrimes(int left, int right) {
        std::vector<bool> composite(right + 1);
        for (int p = 2; p * p <= right; ++p)
            if (!composite[p])
                for (int m = p * p; m <= right; m += p) composite[m] = true;
        std::vector<int> best = {-1, -1};
        int last = -1;
        for (int x = std::max(2, left); x <= right; ++x) {
            if (composite[x]) continue;
            if (last > 0 && (best[0] < 0 || x - last < best[1] - best[0])) best = {last, x};
            last = x;
        }
        return best;
    }
};
