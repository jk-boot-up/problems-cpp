#pragma once

#include <algorithm>

class MaximumXorProduct {
public:
    int maximumXorProduct(long long a, long long b, int n) {
        __extension__ using Wide = unsigned __int128;  // a product of two 50-bit numbers does not fit in 64 bits
        Wide best = 0;
        for (long long x = 0; x < 1LL << n; ++x) {
            best = std::max(best, static_cast<Wide>(a ^ x) * static_cast<Wide>(b ^ x));
        }
        return static_cast<int>(best % 1'000'000'007);
    }
};
