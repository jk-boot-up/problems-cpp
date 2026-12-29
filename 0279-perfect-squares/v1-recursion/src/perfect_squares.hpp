#pragma once

#include <algorithm>

class PerfectSquares {
public:
    int numSquares(int n) {
        if (n == 0) return 0;
        int best = n;
        for (int s = 1; s * s <= n; ++s) best = std::min(best, 1 + numSquares(n - s * s));
        return best;
    }
};
