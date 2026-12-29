#include "../src/add_digits.hpp"

#include "check.hpp"

static AddDigits solution;

static void roots(int num, int expected) { expectEqual(expected, solution.addDigits(num)); }

TEST(rootsTable) {
    roots(38, 2);
    roots(0, 0);
    roots(9, 9);
    roots(10, 1);
    roots(18, 9);
    roots(19, 1);
    roots(2147483647, 1);
}
