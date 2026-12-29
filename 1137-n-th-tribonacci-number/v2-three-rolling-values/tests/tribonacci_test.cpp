#include "../src/tribonacci.hpp"

#include "check.hpp"

static Tribonacci solution;

static void values(int n, int expected) { expectEqual(expected, solution.tribonacci(n)); }

TEST(valuesTable) {
    values(0, 0);
    values(1, 1);
    values(2, 1);
    values(4, 4);
    values(25, 1389537);
    values(37, 2082876103);
}
