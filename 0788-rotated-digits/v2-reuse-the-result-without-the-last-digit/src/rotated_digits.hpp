#pragma once

#include <algorithm>
#include <vector>

class RotatedDigits {
public:
    int rotatedDigits(int n) {
        std::vector<int> digit = {0, 0, 1, 2, 2, 1, 1, 2, 0, 1};
        std::vector<int> state(n + 1);
        int good = 0;
        for (int i = 1; i <= n; ++i) {
            state[i] = std::max(state[i / 10], digit[i % 10]);
            if (state[i] == 1) ++good;
        }
        return good;
    }
};
