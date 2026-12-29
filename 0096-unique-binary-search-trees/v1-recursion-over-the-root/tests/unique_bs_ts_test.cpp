#include "../src/unique_bs_ts.hpp"

#include "check.hpp"

static UniqueBSTs solution;

static void counts(int n, int expected) { expectEqual(expected, solution.numTrees(n)); }

TEST(countsTable) {
    counts(1, 1);
    counts(2, 2);
    counts(3, 5);
    counts(4, 14);
    counts(19, 1767263190);
}
