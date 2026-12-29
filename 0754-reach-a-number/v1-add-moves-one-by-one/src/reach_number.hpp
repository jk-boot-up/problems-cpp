#pragma once

#include <cstdlib>

class ReachNumber {
public:
    int reachNumber(int target) {
        int t = std::abs(target), sum = 0, k = 0;
        while (sum < t || (sum - t) % 2 != 0) sum += ++k;
        return k;
    }
};
