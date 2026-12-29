#pragma once

#include <iterator>
#include <vector>

class CanIWin {
public:
    bool canIWin(int maxChoosableInteger, int desiredTotal) {
        if (desiredTotal <= 0) return true;
        if (maxChoosableInteger * (maxChoosableInteger + 1) / 2 < desiredTotal) return false;
        std::vector<bool> used(maxChoosableInteger + 1);
        return wins(used, desiredTotal);
    }

private:
    bool wins(std::vector<bool>& used, int missing) {
        for (int x = std::ssize(used) - 1; x > 0; --x) {
            if (used[x]) continue;
            if (x >= missing) return true;
            used[x] = true;
            bool win = !wins(used, missing - x);
            used[x] = false;
            if (win) return true;
        }
        return false;
    }
};
