#include "../src/factorial_trailing_zeroes.hpp"

#include "check.hpp"

static FactorialTrailingZeroes solution;

static void counts(int n, int expected) { expectEqual(expected, solution.trailingZeroes(n)); }

TEST(countsTable) {
    counts(3, 0);
    counts(5, 1);
    counts(0, 0);
    counts(25, 6);
    counts(100, 24);
    counts(10000, 2499);
}
