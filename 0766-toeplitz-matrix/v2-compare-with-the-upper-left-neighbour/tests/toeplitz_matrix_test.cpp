#include "../src/toeplitz_matrix.hpp"

#include "check.hpp"

static ToeplitzMatrix solution;

TEST(examples) {
    expectTrue(solution.isToeplitzMatrix({{1, 2, 3, 4}, {5, 1, 2, 3}, {9, 5, 1, 2}}));
    expectFalse(solution.isToeplitzMatrix({{1, 2}, {2, 2}}));
    expectTrue(solution.isToeplitzMatrix({{7}}));
}
