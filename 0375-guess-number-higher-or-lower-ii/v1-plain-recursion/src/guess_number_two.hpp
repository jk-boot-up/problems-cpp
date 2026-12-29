#pragma once

#include <algorithm>
#include <climits>

class GuessNumberTwo {
public:
    int getMoneyAmount(int n) { return cost(1, n); }

private:
    int cost(int lo, int hi) {
        if (lo >= hi) return 0;
        int best = INT_MAX;
        for (int x = lo; x < hi; ++x) best = std::min(best, x + std::max(cost(lo, x - 1), cost(x + 1, hi)));
        return best;
    }
};
