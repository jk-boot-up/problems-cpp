#pragma once

#include <climits>

class DivideTwoIntegers {
public:
    int divide(int dividend, int divisor) {
        if (dividend == INT_MIN && divisor == -1) return INT_MAX;
        bool negative = (dividend < 0) != (divisor < 0);
        int a = dividend > 0 ? -dividend : dividend, b = divisor > 0 ? -divisor : divisor;  // both <= 0
        int quotient = 0;  // kept negative too: 2^31 does not fit in an int, but -2^31 does
        while (a <= b) {
            int chunk = b, multiple = -1;
            while (chunk >= (INT_MIN >> 1) && a <= chunk + chunk) {
                chunk += chunk;
                multiple += multiple;
            }
            a -= chunk;
            quotient += multiple;
        }
        return negative ? quotient : -quotient;
    }
};
