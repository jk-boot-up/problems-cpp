#pragma once

#include <cmath>
#include <cstdlib>

class ReachNumber {
public:
    int reachNumber(int target) {
        long long t = std::abs(target);
        long long k = static_cast<long long>(std::ceil((std::sqrt(8.0 * t + 1) - 1) / 2));
        while ((k * (k + 1) / 2 - t) % 2 != 0) ++k;
        return static_cast<int>(k);
    }
};
