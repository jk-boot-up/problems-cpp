#pragma once

#include <bit>

class MinimizeXor {
public:
    int minimizeXor(int num1, int num2) {
        int left = std::popcount(static_cast<unsigned>(num2)), x = 0;
        for (int bit = 1 << 30; bit > 0 && left > 0; bit >>= 1) {
            if ((num1 & bit) == 0) continue;
            x |= bit;
            --left;
        }
        for (int bit = 1; left > 0; bit <<= 1) {
            if ((x & bit) != 0) continue;
            x |= bit;
            --left;
        }
        return x;
    }
};
