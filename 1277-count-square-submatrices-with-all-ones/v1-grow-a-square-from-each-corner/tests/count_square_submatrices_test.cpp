#include "../src/count_square_submatrices.hpp"

#include "check.hpp"

static CountSquareSubmatrices solution;

TEST(examples) {
    expectEqual(15, solution.countSquares({{0, 1, 1, 1}, {1, 1, 1, 1}, {0, 1, 1, 1}}));
    expectEqual(7, solution.countSquares({{1, 0, 1}, {1, 1, 0}, {1, 1, 0}}));
    expectEqual(0, solution.countSquares({{0}}));
    expectEqual(5, solution.countSquares({{1, 1}, {1, 1}}));
}
