#include "../src/ugly_number.hpp"

#include "check.hpp"

static UglyNumber solution;

static void check(int n, bool expected) { expectEqual(expected, solution.isUgly(n)); }

TEST(checkTable) {
    check(6, true);
    check(1, true);
    check(8, true);
    check(30, true);
    check(14, false);
    check(0, false);
    check(-6, false);
    check(7, false);
    check(2147483647, false);
}
