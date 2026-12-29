#include "../src/power_of_two.hpp"

#include <climits>

#include "check.hpp"

static PowerOfTwo solution;

static void check(int n, bool expected) { expectEqual(expected, solution.isPowerOfTwo(n)); }

TEST(checkTable) {
    check(1, true);
    check(2, true);
    check(16, true);
    check(1073741824, true);
    check(3, false);
    check(0, false);
    check(-16, false);
    check(INT_MIN, false);
    check(2147483647, false);
}
