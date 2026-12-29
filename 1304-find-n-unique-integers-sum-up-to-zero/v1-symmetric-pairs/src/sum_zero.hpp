#pragma once

#include <vector>

class SumZero {
public:
    std::vector<int> sumZero(int n) {
        std::vector<int> out(n);
        for (int k = 1, i = 0; k <= n / 2; ++k) {
            out[i++] = k;
            out[i++] = -k;
        }
        return out;
    }
};
