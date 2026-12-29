#include "../src/perfect_squares.hpp"

#include "check.hpp"

static PerfectSquares solution;

static void counts(int n, int expected) { expectEqual(expected, solution.numSquares(n)); }

TEST(countsTable) {
    counts(12, 3);
    counts(13, 2);
    counts(1, 1);
    counts(16, 1);
    counts(7, 4);
}
