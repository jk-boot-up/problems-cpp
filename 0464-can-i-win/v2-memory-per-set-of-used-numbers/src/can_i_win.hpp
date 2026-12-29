#pragma once

#include <optional>
#include <vector>

class CanIWin {
    std::vector<std::optional<bool>> memo;
    int max = 0;

public:
    bool canIWin(int maxChoosableInteger, int desiredTotal) {
        max = maxChoosableInteger;
        if (desiredTotal <= 0) return true;
        if (max * (max + 1) / 2 < desiredTotal) return false;
        memo = std::vector<std::optional<bool>>(1 << max);
        return wins(0, desiredTotal);
    }

private:
    bool wins(int used, int missing) {
        if (memo[used].has_value()) return *memo[used];
        bool win = false;
        for (int x = max; x > 0 && !win; --x) {
            int bit = 1 << (x - 1);
            if ((used & bit) == 0) win = x >= missing || !wins(used | bit, missing - x);
        }
        memo[used] = win;
        return win;
    }
};
