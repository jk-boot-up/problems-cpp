#pragma once

#include <algorithm>
#include <vector>

class ClosestPrimes {
public:
    std::vector<int> closestPrimes(int left, int right) {
        std::vector<int> best = {-1, -1};
        int last = -1;
        for (int x = std::max(2, left); x <= right; ++x) {
            if (!isPrime(x)) continue;
            if (last > 0 && (best[0] < 0 || x - last < best[1] - best[0])) best = {last, x};
            if (best[0] > 0 && best[1] - best[0] <= 2) break;
            last = x;
        }
        return best;
    }

private:
    bool isPrime(int x) {
        for (int d = 2; d * d <= x; ++d)
            if (x % d == 0) return false;
        return true;
    }
};
