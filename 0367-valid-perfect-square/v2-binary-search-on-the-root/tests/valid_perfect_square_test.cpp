#include "../src/valid_perfect_square.hpp"

#include "check.hpp"

static ValidPerfectSquare solution;

static void check(int num, bool expected) { expectEqual(expected, solution.isPerfectSquare(num)); }

TEST(checkTable) {
    check(1, true);
    check(4, true);
    check(16, true);
    check(2147395600, true);
    check(2, false);
    check(14, false);
    check(2147483647, false);
    check(808201, true);
}
