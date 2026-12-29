#pragma once

class CountGoodNumbers {
public:
    int countGoodNumbers(long long n) {
        long long mod = 1'000'000'007, result = n % 2 == 0 ? 1 : 5, base = 20;
        for (long long e = n / 2; e > 0; e /= 2) {
            if (e % 2 == 1) result = result * base % mod;
            base = base * base % mod;
        }
        return static_cast<int>(result);
    }
};
