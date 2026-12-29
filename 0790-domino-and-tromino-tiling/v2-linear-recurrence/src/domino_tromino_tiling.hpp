#pragma once

#include <algorithm>
#include <vector>

class DominoTrominoTiling {
public:
    int numTilings(int n) {
        long long MOD = 1'000'000'007LL;
        std::vector<long long> f(std::max(3, n + 1));
        f[0] = 1;
        f[1] = 1;
        f[2] = 2;
        for (int i = 3; i <= n; ++i) f[i] = (2 * f[i - 1] + f[i - 3]) % MOD;
        return static_cast<int>(f[n]);
    }
};
