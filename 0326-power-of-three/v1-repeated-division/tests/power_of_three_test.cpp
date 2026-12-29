#include "../src/power_of_three.hpp"

#include "check.hpp"

static PowerOfThree solution;

static void check(int n, bool expected) { expectEqual(expected, solution.isPowerOfThree(n)); }

TEST(checkTable) {
    check(1, true);
    check(3, true);
    check(27, true);
    check(1162261467, true);
    check(0, false);
    check(-1, false);
    check(-27, false);
    check(45, false);
    check(6, false);
    check(2147483647, false);
}
