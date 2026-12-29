#pragma once

#include <algorithm>

class KthLexicographical {
public:
    int findKthNumber(int n, int k) {
        long long x = 1;
        int steps = k - 1;
        while (steps > 0) {
            long long count = 0;
            for (long long from = x, to = x + 1; from <= n; from *= 10, to *= 10) count += std::min(n + 1LL, to) - from;
            if (count <= steps) {
                steps -= static_cast<int>(count);
                ++x;
            } else {
                --steps;
                x *= 10;
            }
        }
        return static_cast<int>(x);
    }
};
