#include "../src/nim_game.hpp"

#include <vector>

#include "check.hpp"

static NimGame solution;

static void wins(int n, bool expected) { expectEqual(expected, solution.canWinNim(n)); }

TEST(winsTable) {
    wins(1, true);
    wins(2, true);
    wins(3, true);
    wins(4, false);
    wins(5, true);
    wins(8, false);
    wins(2147483647, true);
    wins(2147483644, false);
}

TEST(matchesGameTree) {
    std::vector<bool> win(60);
    for (int n = 1; n < 60; ++n)
        for (int k = 1; k <= 3 && k <= n; ++k)
            if (!win[n - k]) win[n] = true;
    for (int n = 1; n < 60; ++n) expectEqual(win[n], solution.canWinNim(n));
}
