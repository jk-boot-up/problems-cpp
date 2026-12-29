#pragma once

#include <algorithm>

class ReduceIntegerToZero {
public:
    int minOperations(int n) {
        while (n % 2 == 0) n /= 2;
        if (n == 1) return 1;
        return 1 + std::min(minOperations(n + 1), minOperations(n - 1));
    }
};
