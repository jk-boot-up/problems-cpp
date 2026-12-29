#pragma once

class SumOfSquareNumbers {
public:
    bool judgeSquareSum(int c) {
        for (int p = 2; static_cast<long long>(p) * p <= c; ++p) {
            int exponent = 0;
            for (; c % p == 0; c /= p) ++exponent;
            if (p % 4 == 3 && exponent % 2 == 1) return false;
        }
        return c % 4 != 3;
    }
};
