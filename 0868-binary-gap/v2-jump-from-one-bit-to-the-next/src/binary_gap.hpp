#pragma once

#include <algorithm>
#include <bit>

class BinaryGap {
public:
    int binaryGap(int n) {
        int best = 0, last = std::countr_zero(static_cast<unsigned>(n));
        for (n &= n - 1; n != 0; n &= n - 1) {
            int at = std::countr_zero(static_cast<unsigned>(n));
            best = std::max(best, at - last);
            last = at;
        }
        return best;
    }
};
