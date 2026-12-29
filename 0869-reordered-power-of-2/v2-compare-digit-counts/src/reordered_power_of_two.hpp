#pragma once

#include <cmath>

class ReorderedPowerOfTwo {
public:
    bool reorderedPowerOf2(int n) {
        long long wanted = signature(n);
        for (int power = 1; power > 0; power <<= 1)
            if (signature(power) == wanted) return true;
        return false;
    }

private:
    long long signature(int x) {
        long long counts = 0;
        for (; x > 0; x /= 10) counts += static_cast<long long>(std::pow(10, x % 10));
        return counts;
    }
};
