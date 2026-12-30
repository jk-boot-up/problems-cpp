#pragma once

#include <algorithm>
#include <numeric>
#include <vector>

class SuperEggDrop {
public:
    int superEggDrop(int k, int n) {
        std::vector<int> moves(n + 1);
        for (int f = 0; f <= n; ++f) moves[f] = f;  // one egg: floor by floor
        for (int e = 2; e <= k; ++e) {
            std::vector<int> fewer = moves;
            moves = std::vector<int>(n + 1);
            for (int f = 1; f <= n; ++f) {
                int lo = 1, hi = f;  // first floor where breaking is at least as bad
                while (lo < hi) {
                    int x = std::midpoint(lo, hi);
                    if (fewer[x - 1] >= moves[f - x]) hi = x;
                    else lo = x + 1;
                }
                int best = std::max(fewer[lo - 1], moves[f - lo]);
                if (lo > 1) best = std::min(best, std::max(fewer[lo - 2], moves[f - lo + 1]));
                moves[f] = 1 + best;
            }
        }
        return moves[n];
    }
};
