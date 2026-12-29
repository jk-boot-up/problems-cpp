#include "../src/minimum_flips.hpp"

#include "check.hpp"

static MinimumFlips solution;

static void flips(int a, int b, int c, int expected) { expectEqual(expected, solution.minFlips(a, b, c)); }

TEST(flipsTable) {
    flips(2, 6, 5, 3);
    flips(4, 2, 7, 1);
    flips(1, 2, 3, 0);
}
