#pragma once

#include <cmath>

class ArrangingCoins {
public:
    int arrangeCoins(int n) { return static_cast<int>((std::sqrt(8.0 * n + 1) - 1) / 2); }
};
