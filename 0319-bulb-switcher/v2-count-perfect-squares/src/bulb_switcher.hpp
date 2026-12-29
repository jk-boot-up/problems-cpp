#pragma once

#include <cmath>

class BulbSwitcher {
public:
    int bulbSwitch(int n) {
        int r = static_cast<int>(std::sqrt(n));
        while (static_cast<long long>(r) * r > n) --r;
        while (static_cast<long long>(r + 1) * (r + 1) <= n) ++r;
        return r;
    }
};
