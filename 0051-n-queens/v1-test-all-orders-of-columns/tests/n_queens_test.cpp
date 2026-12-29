#include "../src/n_queens.hpp"

#include <iterator>

#include "check.hpp"

static NQueens solution;

TEST(four) {
    expectEqual({{".Q..", "...Q", "Q...", "..Q."}, {"..Q.", "Q...", "...Q", ".Q.."}}, solution.solveNQueens(4));
}

TEST(counts) {
    expectEqual(1, std::ssize(solution.solveNQueens(1)));
    expectEqual(92, std::ssize(solution.solveNQueens(8)));
}
