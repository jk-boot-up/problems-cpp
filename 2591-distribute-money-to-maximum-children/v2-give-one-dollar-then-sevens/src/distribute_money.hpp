#pragma once

#include <algorithm>

class DistributeMoney {
public:
    int distMoney(int money, int children) {
        int rest = money - children;
        if (rest < 0) return -1;
        int eights = std::min(rest / 7, children);
        rest -= 7 * eights;
        bool tooMuch = eights == children && rest > 0, four = eights == children - 1 && rest == 3;
        return tooMuch || four ? eights - 1 : eights;
    }
};
