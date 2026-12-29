#pragma once

#include <vector>

class MusicPlaylists {
    static constexpr long long MOD = 1'000'000'007;

public:
    int numMusicPlaylists(int n, int goal, int k) {
        std::vector<long long> factorial(n + 1);
        factorial[0] = 1;
        for (int i = 1; i <= n; ++i) factorial[i] = factorial[i - 1] * i % MOD;
        long long sum = 0;
        for (int m = k + 1; m <= n; ++m) {
            long long term = power(m - k, goal - k) * power(factorial[n - m] * factorial[m - k] % MOD, MOD - 2) % MOD;
            sum += (n - m) % 2 == 0 ? term : MOD - term;
        }
        return static_cast<int>(sum % MOD * factorial[n] % MOD);
    }

private:
    long long power(long long base, long long exponent) {
        long long result = 1;
        for (base %= MOD; exponent > 0; exponent >>= 1, base = base * base % MOD)
            if ((exponent & 1) == 1) result = result * base % MOD;
        return result;
    }
};
