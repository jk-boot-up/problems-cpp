#pragma once

#include <vector>

class SumZero {
public:
    std::vector<int> sumZero(int n) {
        std::vector<int> out(n);
        for (int i = 1; i < n; ++i) {
            out[i - 1] = i;
            out[n - 1] -= i;
        }
        return out;
    }
};
