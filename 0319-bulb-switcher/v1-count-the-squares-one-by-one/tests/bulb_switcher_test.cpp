#include "../src/bulb_switcher.hpp"

#include <vector>

#include "check.hpp"

static BulbSwitcher solution;

static void bulbs(int n, int expected) { expectEqual(expected, solution.bulbSwitch(n)); }

TEST(bulbsTable) {
    bulbs(0, 0);
    bulbs(1, 1);
    bulbs(3, 1);
    bulbs(4, 2);
    bulbs(10, 3);
    bulbs(99, 9);
    bulbs(100, 10);
    bulbs(1000000000, 31622);
}

TEST(matchesSimulation) {
    for (int n = 0; n <= 60; ++n) {
        std::vector<bool> on(n + 1);
        for (int i = 1; i <= n; ++i)
            for (int k = i; k <= n; k += i) on[k] = !on[k];
        int c = 0;
        for (int k = 1; k <= n; ++k)
            if (on[k]) ++c;
        expectEqual(c, solution.bulbSwitch(n));
    }
}
