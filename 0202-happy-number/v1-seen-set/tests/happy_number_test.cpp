#include "../src/happy_number.hpp"

#include "check.hpp"

static HappyNumber solution;

static void checks(int n, bool expected) { expectEqual(expected, solution.isHappy(n)); }

TEST(checksTable) {
    checks(19, true);
    checks(2, false);
    checks(1, true);
    checks(7, true);
    checks(4, false);
}
