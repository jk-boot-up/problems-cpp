#pragma once

#include <vector>

class DivisorGame {
public:
    bool divisorGame(int n) {
        std::vector<bool> wins(n + 1);
        for (int m = 2; m <= n; ++m)
            for (int x = 1; x < m && !wins[m]; ++x) wins[m] = m % x == 0 && !wins[m - x];
        return wins[n];
    }
};
