#pragma once

#include <bit>

class StepsToZero {
public:
    int numberOfSteps(int num) {
        if (num == 0) return 0;
        return std::popcount(static_cast<unsigned>(num)) + 31 - std::countl_zero(static_cast<unsigned>(num));
    }
};
