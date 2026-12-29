#pragma once

#include <utility>
#include <vector>

class KnightDialer {
    inline static const std::vector<std::vector<int>> MOVES = {{4, 6}, {6, 8},    {7, 9}, {4, 8}, {0, 3, 9},
                                                               {},     {0, 1, 7}, {2, 6}, {1, 3}, {2, 4}};

public:
    int knightDialer(int n) {
        int mod = 1'000'000'007;
        std::vector<long long> ways(10, 1);
        for (int step = 1; step < n; ++step) {
            std::vector<long long> next(10);
            for (int d = 0; d < 10; ++d) {
                for (int from : MOVES[d]) next[d] += ways[from];
                next[d] %= mod;
            }
            ways = std::move(next);
        }
        long long total = 0;
        for (long long w : ways) total += w;
        return static_cast<int>(total % mod);
    }
};
