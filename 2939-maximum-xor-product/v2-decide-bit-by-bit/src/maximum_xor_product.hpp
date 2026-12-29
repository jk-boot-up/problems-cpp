#pragma once

class MaximumXorProduct {
public:
    int maximumXorProduct(long long a, long long b, int n) {
        long long p = (a >> n) << n, q = (b >> n) << n;
        for (int i = n - 1; i >= 0; --i) {
            long long bit = 1LL << i;
            if ((a & bit) == (b & bit)) {
                p |= bit;
                q |= bit;
            } else if (p < q) p |= bit;
            else q |= bit;
        }
        int mod = 1'000'000'007;
        return static_cast<int>(p % mod * (q % mod) % mod);
    }
};
