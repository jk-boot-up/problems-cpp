#pragma once

#include <bit>

class OneBitOperations {
public:
    int minimumOneBitOperations(int n) {
        if (n == 0) return 0;
        int high = static_cast<int>(std::bit_floor(static_cast<unsigned>(n)));
        return 2 * high - 1 - minimumOneBitOperations(n ^ high);
    }
};
