#include "../src/power_of_four.hpp"

#include <climits>

#include "check.hpp"

static PowerOfFour solution;

static void check(int n, bool expected) { expectEqual(expected, solution.isPowerOfFour(n)); }

TEST(checkTable) {
    check(1, true);
    check(4, true);
    check(16, true);
    check(1073741824, true);
    check(2, false);
    check(8, false);
    check(5, false);
    check(0, false);
    check(-4, false);
    check(INT_MIN, false);
}
