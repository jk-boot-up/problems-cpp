#include "../src/domino_tromino_tiling.hpp"

#include "check.hpp"

static DominoTrominoTiling solution;

static void counts(int n, int expected) { expectEqual(expected, solution.numTilings(n)); }

TEST(countsTable) {
    counts(1, 1);
    counts(2, 2);
    counts(3, 5);
    counts(4, 11);
    counts(5, 24);
    counts(30, 312342182);
}
