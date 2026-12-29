#include "../src/ugly_number_ii.hpp"

#include "check.hpp"

static UglyNumberII solution;

static void nth(int n, int expected) { expectEqual(expected, solution.nthUglyNumber(n)); }

TEST(nthTable) {
    nth(1, 1);
    nth(2, 2);
    nth(7, 8);
    nth(10, 12);
    nth(11, 15);
    nth(1690, 2123366400);
}
