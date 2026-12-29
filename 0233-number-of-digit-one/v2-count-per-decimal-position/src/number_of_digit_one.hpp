#pragma once

class NumberOfDigitOne {
public:
    int countDigitOne(int n) {
        long long count = 0;
        for (long long p = 1; p <= n; p *= 10) {
            long long high = n / (10 * p), digit = n / p % 10, low = n % p;
            count += high * p;
            if (digit > 1) count += p;
            else if (digit == 1) count += low + 1;
        }
        return static_cast<int>(count);
    }
};
