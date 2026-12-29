#pragma once

#include <vector>

class DominoTrominoTiling {
public:
    int numTilings(int n) {
        long long mod = 1'000'000'007;
        std::vector<long long> full(n + 1);
        std::vector<long long> part(n + 1);
        full[0] = full[1] = part[1] = 1;
        for (int i = 2; i <= n; ++i) {
            full[i] = (full[i - 1] + full[i - 2] + 2 * part[i - 2]) % mod;
            part[i] = (full[i - 1] + part[i - 1]) % mod;
        }
        return static_cast<int>(full[n]);
    }
};
