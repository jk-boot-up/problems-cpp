#include "../src/matrix_diagonal_sum.hpp"

#include "check.hpp"

static MatrixDiagonalSum solution;

TEST(examples) {
    expectEqual(25, solution.diagonalSum({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
    expectEqual(8, solution.diagonalSum({{1, 1, 1, 1}, {1, 1, 1, 1}, {1, 1, 1, 1}, {1, 1, 1, 1}}));
    expectEqual(5, solution.diagonalSum({{5}}));
}
