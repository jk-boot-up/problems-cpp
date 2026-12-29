#pragma once

class ConsecutiveNumbersSum {
public:
    int consecutiveNumbersSum(int n) {
        while (n % 2 == 0) n /= 2;
        int ways = 1;
        for (int p = 3; p * p <= n; p += 2) {
            int exponent = 0;
            for (; n % p == 0; n /= p) ++exponent;
            ways *= exponent + 1;
        }
        return n > 1 ? ways * 2 : ways;
    }
};
