#include "../src/unique_paths.hpp"

#include "check.hpp"

static UniquePaths solution;

static void counts(int m, int n, int expected) { expectEqual(expected, solution.uniquePaths(m, n)); }

TEST(countsTable) {
    counts(3, 7, 28);
    counts(3, 2, 3);
    counts(1, 1, 1);
    counts(10, 10, 48620);
}
