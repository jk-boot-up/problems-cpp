#include "../src/n_queens_ii.hpp"

#include "check.hpp"

static NQueensII solution;

static void counts(int n, int expected) { expectEqual(expected, solution.totalNQueens(n)); }

TEST(countsTable) {
    counts(1, 1);
    counts(2, 0);
    counts(3, 0);
    counts(4, 2);
    counts(5, 10);
    counts(8, 92);
    counts(9, 352);
}
