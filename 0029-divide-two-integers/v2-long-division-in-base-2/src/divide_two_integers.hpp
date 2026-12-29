#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>

class DivideTwoIntegers {
public:
    int divide(int dividend, int divisor) {
        long long rest = std::abs(static_cast<long long>(dividend)), d = std::abs(static_cast<long long>(divisor)),
                  quotient = 0;
        for (int i = 31; i >= 0; --i) {
            if (d << i > rest) continue;
            rest -= d << i;
            quotient |= 1LL << i;
        }
        if ((dividend < 0) != (divisor < 0)) quotient = -quotient;
        return static_cast<int>(std::min<long long>(quotient, INT_MAX));
    }
};
