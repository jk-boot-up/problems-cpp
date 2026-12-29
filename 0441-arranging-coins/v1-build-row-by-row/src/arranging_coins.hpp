#pragma once

class ArrangingCoins {
public:
    int arrangeCoins(int n) {
        int row = 0;
        while (n > row) n -= ++row;
        return row;
    }
};
