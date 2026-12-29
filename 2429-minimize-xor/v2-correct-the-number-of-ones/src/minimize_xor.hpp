#pragma once

#include <bit>

class MinimizeXor {
public:
    int minimizeXor(int num1, int num2) {
        int x = num1, missing = std::popcount(static_cast<unsigned>(num2)) - std::popcount(static_cast<unsigned>(num1));
        for (; missing > 0; --missing) x |= x + 1;
        for (; missing < 0; ++missing) x &= x - 1;
        return x;
    }
};
