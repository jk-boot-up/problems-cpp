#pragma once

class UglyNumber {
public:
    bool isUgly(int n) {
        if (n <= 0) return false;
        for (int p = 2; static_cast<long long>(p) * p <= n; ++p) {
            while (n % p == 0) {
                if (p > 5) return false;
                n /= p;
            }
        }
        return n <= 5;
    }
};
